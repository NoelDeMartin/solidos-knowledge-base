#!/usr/bin/env python3
"""Check config/taxonomy.ttl: it must parse, labels must be unambiguous, and the
SHACL shapes in config/shapes.ttl must pass.

Label rules (also written as SHACL-SPARQL constraints in shapes.ttl):
  L1. A label (prefLabel or altLabel) used by two concepts, compared ignoring case and
      per language, is an error unless BOTH concepts have a skos:scopeNote that starts
      with "Disambiguation" (AGENTS.md section 7.1, "Shared labels").
  L2. One concept must not carry two labels that differ only by case (or prefLabel
      repeated as altLabel).

L1 and L2 always run (rdflib only). The full SHACL run needs pyshacl and is skipped with
a notice if it is not installed. Usage: check_taxonomy.py [taxonomy.ttl]. Exit code 1 on errors, else 0. Warnings do not fail.
"""
import sys
from collections import defaultdict
from pathlib import Path

from rdflib import Graph, RDF
from rdflib.namespace import SKOS

root = Path(__file__).resolve().parent.parent
tax = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "config" / "taxonomy.ttl"
shapes = root / "config" / "shapes.ttl"
errors = warnings = 0


def name(g, c):
    pl = next(iter(g.objects(c, SKOS.prefLabel)), None)
    return f'{str(c).split("#")[-1]} ("{pl}")' if pl else str(c)


g = Graph()
try:
    g.parse(tax, format="turtle")
except Exception as e:  # rdflib raises several parser exception types
    print(f"  E: taxonomy.ttl does not parse: {str(e).splitlines()[0]}")
    sys.exit(1)

concepts = set(g.subjects(RDF.type, SKOS.Concept))
print(f"  ℹ  {len(concepts)} concepts parsed")


def disambiguated(c):
    return any(str(n).startswith("Disambiguation") for n in g.objects(c, SKOS.scopeNote))


# L1: shared labels
by_label = defaultdict(set)
for c in concepts:
    for p in (SKOS.prefLabel, SKOS.altLabel):
        for lit in g.objects(c, p):
            by_label[(str(lit).lower(), lit.language)].add(c)
for (label, _), owners in sorted(by_label.items()):
    if len(owners) > 1:
        bad = [c for c in owners if not disambiguated(c)]
        names = ", ".join(sorted(name(g, c) for c in owners))
        if bad:
            errors += 1
            print(f'  E: label "{label}" is shared by {names}; no "Disambiguation" scope note on: '
                  + ", ".join(sorted(name(g, c) for c in bad)))
        else:
            warnings += 1
            print(f'  W: label "{label}" is shared by {names} (disambiguated by scope notes)')

# L2: two labels of one concept that differ only by case
for c in sorted(concepts, key=str):
    seen = defaultdict(list)
    for p in (SKOS.prefLabel, SKOS.altLabel):
        for lit in g.objects(c, p):
            seen[(str(lit).lower(), lit.language)].append(str(lit))
    for (label, _), forms in seen.items():
        if len(forms) > 1:
            errors += 1
            print(f"  E: {name(g, c)} has labels that differ only by case: {sorted(forms)}")

# Full SHACL run
try:
    from pyshacl import validate
except ImportError:
    print("  ℹ  pyshacl not installed: SHACL shapes were not run (pip install pyshacl)")
else:
    sg = Graph().parse(shapes, format="turtle")
    conforms, report_graph, _ = validate(g, shacl_graph=sg, inference="none", advanced=True)
    from rdflib.namespace import SH
    for res in report_graph.subjects(RDF.type, SH.ValidationResult):
        sev = report_graph.value(res, SH.resultSeverity)
        focus = report_graph.value(res, SH.focusNode)
        msg = report_graph.value(res, SH.resultMessage)
        if sev == SH.Violation:
            # L1/L2 are already reported above; only count other shape violations here
            if msg and ("also a label of another concept" in str(msg) or "differ only by case" in str(msg)):
                continue
            errors += 1
            print(f"  E: SHACL: {name(g, focus)}: {msg}")
        else:
            warnings += 1
            print(f"  W: SHACL: {name(g, focus)}: {msg}")
    print("  ℹ  SHACL shapes: " + ("conform" if conforms else "see messages above"))

print(f"  {errors} error(s), {warnings} warning(s)")
sys.exit(1 if errors else 0)
