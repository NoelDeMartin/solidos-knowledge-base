#!/usr/bin/env python3
"""Build the JSON data for the maintainer web app (site/).

Reads config/*.ttl with rdflib, the glossary and the proposal drafts as Markdown,
and the concept pages' frontmatter. Writes site/data/*.json. Read-only on inputs.

Usage: python scripts/build_site_data.py [output_dir]   (default: site/data)
"""
import json, re, sys
from collections import Counter, defaultdict
from pathlib import Path
from rdflib import Graph, Literal, URIRef
from rdflib.namespace import RDF, RDFS, SKOS, OWL, DCTERMS, FOAF, XSD

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "site" / "data"
WIKI = URIRef("https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/knowledgebasevocabulary.ttl#")
SH = "http://www.w3.org/ns/shacl#"


def short(u):
    u = str(u)
    for p, n in (("wiki:", str(WIKI)), ("skos:", str(SKOS)), ("dcterms:", str(DCTERMS)), ("foaf:", str(FOAF)),
                 ("rdf:", str(RDF)), ("rdfs:", str(RDFS)), ("owl:", str(OWL)), ("xsd:", str(XSD))):
        if u.startswith(n):
            return p + u[len(n):]
    return u.split("#")[-1] if "#" in u else u


def lit(g, s, p):
    vals = sorted(g.objects(s, p), key=lambda o: (getattr(o, "language", "") or "") != "en")
    return str(vals[0]) if vals else ""


def load(name):
    g = Graph()
    g.parse(ROOT / "config" / name, format="turtle")
    return g


def write(name, data):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")


# ---- concept page map (x-solidos-concept -> wiki page) -----------------------
def concept_pages():
    m = {}
    for f in sorted((ROOT / "wiki" / "concepts").glob("*.md")):
        t = f.read_text(encoding="utf-8")
        mm = re.search(r"^x-solidos-concept:\s*\"?([^\s\"]+)", t, re.M)
        if mm:
            m[mm.group(1).split("#")[-1]] = "wiki/concepts/" + f.name
    return m


# ---- taxonomy ----------------------------------------------------------------
def taxonomy():
    g = load("taxonomy.ttl")
    pages = concept_pages()
    nodes = {}
    for c in g.subjects(RDF.type, SKOS.Concept):
        cid = str(c).split("#")[-1]
        alts = sorted({str(o).strip() for o in g.objects(c, SKOS.altLabel)})
        notes = [str(o) for o in g.objects(c, SKOS.scopeNote)]
        nodes[cid] = {
            "id": cid, "label": lit(g, c, SKOS.prefLabel) or cid, "alt": alts,
            "def": lit(g, c, SKOS.definition), "note": notes[0] if notes else "",
            "proposed": any(n.startswith("Proposed") for n in notes),
            "source": [str(o) for o in g.objects(c, URIRef("http://purl.org/dc/terms/source"))],
            "parents": [str(b).split("#")[-1] for b in g.objects(c, SKOS.broader)],
            "children": [], "page": pages.get(cid, ""),
        }
    for n in nodes.values():
        for p in n["parents"]:
            if p in nodes:
                nodes[p]["children"].append(n["id"])
    for n in nodes.values():
        n["children"].sort(key=lambda i: nodes[i]["label"].lower())
    roots = sorted([i for i, n in nodes.items() if not n["parents"]], key=lambda i: nodes[i]["label"].lower())
    return {"nodes": nodes, "roots": roots}


# ---- vocabulary --------------------------------------------------------------
def vocabulary():
    v = load("vocab.ttl")
    shapes = load("shapes.ttl")
    sources = load("sources.ttl")
    tax = load("taxonomy.ttl")

    onto = next(v.subjects(RDF.type, OWL.Ontology), None)
    ontology = {
        "iri": str(onto) if onto else "", "label": lit(v, onto, RDFS.label) if onto else "",
        "comment": lit(v, onto, RDFS.comment) if onto else "", "version": lit(v, onto, OWL.versionInfo) if onto else "",
    }
    defined = {}
    for s in set(v.subjects(RDF.type, RDFS.Class)) | set(v.subjects(RDF.type, RDF.Property)):
        defined[str(s)] = {
            "term": short(s), "kind": "class" if (s, RDF.type, RDFS.Class) in v else "property",
            "label": lit(v, s, RDFS.label), "comment": lit(v, s, RDFS.comment),
            "range": short(next(v.objects(s, RDFS.range), "")) if (s, RDFS.range, None) in v else "",
        }

    # shape constraints per (target class, path)
    constraints = defaultdict(dict)
    for ns in shapes.subjects(RDF.type, URIRef(SH + "NodeShape")):
        for tc in shapes.objects(ns, URIRef(SH + "targetClass")):
            for ps in shapes.objects(ns, URIRef(SH + "property")):
                path = shapes.value(ps, URIRef(SH + "path"))
                if path is None:
                    continue
                c = {}
                for k in ("minCount", "maxCount"):
                    x = shapes.value(ps, URIRef(SH + k))
                    if x is not None:
                        c[k] = int(x)
                dt = shapes.value(ps, URIRef(SH + "datatype"))
                if dt is not None:
                    c["datatype"] = short(dt)
                sev = shapes.value(ps, URIRef(SH + "severity"))
                if sev is not None:
                    c["severity"] = short(sev).replace(SH, "")
                constraints[short(tc)][short(path)] = c
    sparql = []
    for ns in shapes.subjects(RDF.type, URIRef(SH + "NodeShape")):
        tc = short(next(shapes.objects(ns, URIRef(SH + "targetClass")), ""))
        for sp in shapes.objects(ns, URIRef(SH + "sparql")):
            sparql.append({"class": tc, "message": str(shapes.value(sp, URIRef(SH + "message")) or ""),
                           "severity": short(shapes.value(sp, URIRef(SH + "severity")) or "").replace(SH, "")})

    # usage in data
    def usage(g, cls):
        subs = list(g.subjects(RDF.type, cls))
        cnt, vals = Counter(), defaultdict(Counter)
        for s in subs:
            seen = set()
            for p, o in g.predicate_objects(s):
                if p == RDF.type:
                    continue
                cnt[str(p)] += 1
                seen.add(str(p))
                if isinstance(o, Literal) and str(p).startswith(str(WIKI)):
                    vals[str(p)][str(o)] += 1
        return len(subs), cnt, vals

    classes = []
    for name, g, cls in (("wiki:Source", sources, WIKI + "Source"), ("skos:Concept", tax, SKOS.Concept)):
        n, cnt, vals = usage(g, URIRef(cls))
        props = []
        for p, c in sorted(cnt.items(), key=lambda kv: -kv[1]):
            sp = short(p)
            d = defined.get(p, {})
            props.append({
                "property": sp, "used_by": c, "label": d.get("label", ""), "comment": d.get("comment", ""),
                "defined_here": p in defined, "constraint": constraints.get(name, {}).get(sp, {}),
                "values": dict(vals.get(p, {})) if len(vals.get(p, {})) <= 12 else {},
            })
        classes.append({"term": name, "instances": n, "defined_here": str(cls) in defined,
                        "label": defined.get(str(cls), {}).get("label", ""),
                        "comment": defined.get(str(cls), {}).get("comment", ""), "properties": props})
    # class graph: edges are properties whose object is a resource, aggregated by (subject class, property, object class)
    ANY = "rdfs:Resource"
    edge_cnt, node_cnt = Counter(), Counter()
    for g in (sources, tax):
        types = defaultdict(set)
        for s, o in g.subject_objects(RDF.type):
            types[s].add(short(o))
        for s, p, o in g:
            if p == RDF.type or not isinstance(o, URIRef):
                continue
            for st in (types.get(s) or {ANY}):
                for ot in (types.get(o) or {ANY}):
                    edge_cnt[(st, short(p), ot)] += 1
        for s, ts in types.items():
            for t in ts:
                node_cnt[t] += 1
    nodes = {}
    def node(t, kind, label=None, comment=""):
        nodes.setdefault(t, {"id": t, "kind": kind, "label": label or t, "instances": node_cnt.get(t, 0), "comment": comment})
    for t in node_cnt:
        node(t, "rdf")
    node(ANY, "rdf", "Web resource (untyped IRI)")
    nodes[ANY]["instances"] = 0
    edges = [{"from": a, "to": c, "label": p, "count": n, "kind": "rdf"} for (a, p, c), n in sorted(edge_cnt.items())]
    for e in edges:
        node(e["from"], "rdf"); node(e["to"], "rdf")
    for t, n in nodes.items():
        n["defined_here"] = any(d["term"] == t for d in defined.values())
    # links that exist outside RDF: wiki page frontmatter
    nodes["wiki page"] = {"id": "wiki page", "kind": "system", "label": "Wiki page (OKF Markdown)", "instances": len([p for p in (ROOT / "wiki").rglob("*.md") if p.read_text(encoding="utf-8").startswith("---")]), "comment": "frontmatter, not RDF", "defined_here": False}
    nodes["raw file"] = {"id": "raw file", "kind": "system", "label": "Raw file", "instances": len([p for p in (ROOT / "raw").rglob("*") if p.is_file() and not p.name.startswith(("_", ".")) and p.relative_to(ROOT).as_posix() != "raw/README.md"]), "comment": "snapshot under raw/, not RDF", "defined_here": False}
    edges.append({"from": "wiki page", "to": "skos:Concept", "label": "x-solidos-concept", "count": len(list((ROOT / "wiki" / "concepts").glob("*.md"))), "kind": "system"})
    edges.append({"from": "wiki page", "to": "raw file", "label": "sources", "count": sum(len(re.findall(r"resource:", p.read_text(encoding="utf-8").split("\n---\n")[0])) for p in (ROOT / "wiki").rglob("*.md") if p.read_text(encoding="utf-8").startswith("---")), "kind": "system"})
    graph = {"nodes": list(nodes.values()), "edges": edges}
    return {"ontology": ontology, "graph": graph, "classes": classes, "defined": list(defined.values()), "sparql_constraints": sparql}


# ---- sources -----------------------------------------------------------------
def sources():
    g = load("sources.ttl")
    out = []
    for s in sorted(g.subjects(RDF.type, URIRef(WIKI + "Source")), key=str):
        gv = lambda p: str(next(g.objects(s, URIRef(p)), "")) if (s, URIRef(p), None) in g else ""
        out.append({
            "id": str(s).split("#")[-1], "title": lit(g, s, DCTERMS.title), "description": lit(g, s, DCTERMS.description),
            "url": gv(str(DCTERMS.source)), "publisher": gv(str(DCTERMS.publisher)),
            "type": gv(str(WIKI) + "sourceType"), "authority": gv(str(WIKI) + "authority"),
            "schedule": gv(str(WIKI) + "updateSchedule"), "last_ingested": gv(str(WIKI) + "lastIngested"), "modified": gv(str(DCTERMS.modified)),
            "page": gv(str(FOAF.page)),
            "extra": {short(p): str(o) for p, o in g.predicate_objects(s)
                      if short(p) not in ("rdf:type", "dcterms:title", "dcterms:description", "dcterms:source",
                                          "dcterms:publisher", "wiki:sourceType", "wiki:authority",
                                          "wiki:updateSchedule", "wiki:lastIngested", "dcterms:modified", "foaf:page")},
        })
    text = (ROOT / "config" / "sources.ttl").read_text(encoding="utf-8")
    mm = re.search(r"updateSchedule values can be:\s*(.+)", text)
    schedules = [x.strip() for x in mm.group(1).split(",")] if mm else ["manual-review", "on-change", "weekly", "monthly", "quarterly"]
    return {"sources": out, "schedules": schedules}


# ---- markdown helpers (proposals, glossary) ----------------------------------
def parse_md(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    doc = {"title": "", "sections": []}
    cur = {"heading": "", "paragraphs": [], "bullets": [], "tables": []}
    tbl = None
    for ln in lines:
        if ln.startswith("# "):
            doc["title"] = ln[2:].strip(); continue
        if ln.startswith("## "):
            doc["sections"].append(cur); cur = {"heading": ln[3:].strip(), "paragraphs": [], "bullets": [], "tables": []}; tbl = None; continue
        if ln.startswith("|"):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if tbl is None:
                tbl = {"header": cells, "rows": []}; cur["tables"].append(tbl)
            elif all(re.fullmatch(r":?-+:?", c) for c in cells):
                pass
            else:
                tbl["rows"].append(cells)
            continue
        tbl = None
        if re.match(r"^(- |\d+\. )", ln):
            cur["bullets"].append(re.sub(r"^(- |\d+\. )", "", ln))
        elif ln.strip():
            cur["paragraphs"].append(ln.strip())
    doc["sections"].append(cur)
    doc["sections"] = [s for s in doc["sections"] if s["heading"] or s["paragraphs"] or s["bullets"] or s["tables"]]
    return doc


def findings():
    d = ROOT / "reports" / "proposals"
    return {"documents": [dict(parse_md(f), file="reports/proposals/" + f.name) for f in sorted(d.glob("*.md"))
                          if f.name.lower() != "readme.md"] if d.is_dir() else []}


def glossary():
    p = ROOT / "wiki" / "glossary.md"
    entries = []
    if p.exists():
        for ln in p.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^- \*\*\[(.+?)\]\((.+?)\)\*\*(?: \(also: (.*?)\))?: (.*)$", ln)
            if m:
                entries.append({"term": m.group(1), "page": "wiki/" + m.group(2),
                                "alt": [a.strip() for a in (m.group(3) or "").split(",") if a.strip()],
                                "description": m.group(4)})
    return {"entries": entries}


# ---- wiki overview -----------------------------------------------------------
def fm_fields(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    fm = m.group(1)
    g = lambda k: (re.search(r"^%s:\s*(.*)$" % re.escape(k), fm, re.M) or [None, ""])[1].strip().strip('"')
    return {"type": g("type"), "title": g("title"), "status": g("status"), "generated_by": re.search(r"^  by:\s*(.*)$", fm, re.M).group(1).strip() if re.search(r"^  by:", fm, re.M) else "",
            "generated_at": re.search(r"^  at:\s*\"?([^\"\n]+)", fm, re.M).group(1) if re.search(r"^  at:", fm, re.M) else "",
            "stale_after": g("stale_after"), "verified": bool(re.search(r"^verified:", fm, re.M)),
            "sources": re.findall(r"resource:\s*(\S+)", fm)}


def wiki():
    import datetime, os
    today = datetime.date.today().isoformat()
    pages = []
    for f in sorted((ROOT / "wiki").rglob("*.md")):
        rel = f.relative_to(ROOT).as_posix()
        text = f.read_text(encoding="utf-8")
        d = fm_fields(text)
        kind = ("concept" if "/concepts/" in rel else "analysis" if "/analyses/" in rel else "decision" if "/decisions/" in rel else "root")
        if d is None:
            pages.append({"path": rel, "kind": kind, "type": "(no frontmatter)", "status": "", "title": f.stem, "sources": 0, "verified": False, "stale": False})
            continue
        cited = []
        for s in d["sources"]:
            cited.append(os.path.normpath(os.path.join(os.path.dirname(rel), s)).replace("\\", "/"))
        pages.append({"path": rel, "kind": kind, "type": d["type"] or "(bundle index)", "status": d["status"], "title": d["title"], "generated_by": d["generated_by"],
                      "generated_at": d["generated_at"], "stale_after": d["stale_after"], "verified": d["verified"], "sources": len(cited), "cited": cited,
                      "stale": bool(d["stale_after"] and d["stale_after"][:10] < today)})
    # raw files
    raw = []
    for f in sorted((ROOT / "raw").rglob("*")):
        if f.is_file() and not f.name.startswith(("_", ".")) and f.relative_to(ROOT).as_posix() != "raw/README.md":
            rel = f.relative_to(ROOT).as_posix()
            parts = rel.split("/")
            raw.append({"path": rel, "folder": parts[1], "sub": parts[2] if len(parts) > 3 else "", "ext": f.suffix.lstrip(".") or "(none)", "bytes": f.stat().st_size})
    cited_all = {c for p in pages for c in p.get("cited", [])}
    for r in raw:
        r["cited"] = r["path"] in cited_all
    for p in pages:
        p.pop("cited", None)
    read = lambda n: (ROOT / "wiki" / n).read_text(encoding="utf-8") if (ROOT / "wiki" / n).exists() else ""
    return {"generated": today, "pages": pages, "raw": raw, "known_issues": read("known-issues.md"), "log": read("log.md")}


# ---- user view: searchable page index ----------------------------------------
def body_of(text):
    m = re.match(r"---\n.*?\n---\n", text, re.S)
    return text[m.end():] if m else text


def user_index():
    import os
    tax = taxonomy()
    N = tax["nodes"]
    anc = {}
    def ancestors(i):
        if i in anc:
            return anc[i]
        out = [i]
        for p in N[i]["parents"]:
            for a in ancestors(p):
                if a not in out:
                    out.append(a)
        anc[i] = out
        return out
    for i in N:
        ancestors(i)

    items, bodies = [], {}
    page_by_path = {}
    raw_items = []
    for f in sorted((ROOT / "wiki").rglob("*.md")):
        rel = f.relative_to(ROOT).as_posix()
        if rel in ("wiki/index.md", "wiki/log.md", "wiki/known-issues.md", "wiki/glossary.md", "wiki/faq.md") or f.name == "README.md" or "/decisions/" in rel:
            continue
        text = f.read_text(encoding="utf-8")
        fm = re.match(r"---\n(.*?)\n---\n", text, re.S)
        if not fm:
            continue
        fmt = fm.group(1)
        g = lambda k: (re.search(r"^%s:\s*(.*)$" % re.escape(k), fmt, re.M) or [None, ""])[1].strip().strip('"')
        body = body_of(text)
        kind = "concept" if "/concepts/" in rel else ("digest" if g("type") == "digest" else "overview")
        iid = rel[len("wiki/"):-3]
        cm = re.search(r"x-solidos-concept:\s*\S+#(\S+)", fmt)
        cid = cm.group(1) if cm else ""
        scope = re.search(r"x-solidos-scope:\n((?:  .*\n)+)", text)
        sc = scope.group(1) if scope else ""
        sg = lambda k: (re.search(r"^\s+%s:\s*(.*)$" % k, sc, re.M) or [None, ""])[1].strip().strip('"')
        period = sg("period")
        pm = re.match(r"(\d{4})[-/]?(?:\d{2})?\s*/\s*(\d{4})", period) or re.match(r"(\d{4})", period)
        years = [int(pm.group(1)), int(pm.group(pm.lastindex))] if pm else []
        majors = sorted({int(x) for x in re.findall(r"mashlib (?:v)?(\d+)\.", sg("versions"), re.I)})
        srcs = [os.path.normpath(os.path.join(os.path.dirname(rel), s)).replace("\\", "/") for s in re.findall(r"resource:\s*(\S+)", fmt)]
        n_new = len(re.findall(r"new interface", body, re.I)); n_old = len(re.findall(r"old interface", body, re.I))
        iface = sg("interface")
        nohead = "\n".join(l for l in body.splitlines() if not l.startswith("#"))
        paras = [p.strip() for p in nohead.split("\n\n") if p.strip() and not p.startswith("- ") and not p.startswith("|")]
        snippet = re.sub(r"\[src: [^\]]+\]", "", re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", paras[0] if paras else ""))[:300].strip()
        plain = re.sub(r"\[src: [^\]]+\]", " ", body)
        plain = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", plain)
        plain = re.sub(r"[`*#|>_]", " ", plain)
        plain = re.sub(r"\s+", " ", plain)
        node = N.get(cid)
        it = {
            "id": iid, "kind": kind, "title": g("title"), "description": g("description"), "snippet": snippet,
            "concept": cid, "labels": ([node["label"]] + node["alt"]) if node else [],
            "topics": ancestors(cid) if cid in N else [], "path": rel,
            "n_new": n_new, "n_old": n_old,
            "old_only": iface == "old" or (n_new == 0 and n_old >= 3),
            "conflict": bool(re.search(r"^#+ .*conflict", body, re.I | re.M)),
            "thin": len(srcs) <= 2 and kind == "concept",
            "years": years, "mashlib": majors,
            "source_types": sorted({s.split("/")[1] for s in srcs if s.startswith("raw/")}),
            "sources": srcs, "text": plain[:5000],
        }
        raw_items.append((it, body, rel))
        page_by_path[rel] = iid
    # FAQ
    fq = (ROOT / "wiki" / "faq.md")
    if fq.exists():
        t = fq.read_text(encoding="utf-8")
        for k, blk in enumerate(re.split(r"^## ", t, flags=re.M)[1:]):
            q, _, a = blk.partition("\n")
            body = a.strip()
            plain = re.sub(r"\s+([,.;])", r"\1", re.sub(r"(,\s*)+(?=[.,;])", "", re.sub(r"\[src: [^\]]+\]", "", re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", body))))
            slug = re.sub(r"[^a-z0-9]+", "-", q.lower()).strip("-")[:60]
            srcs = sorted(set(re.findall(r"\[src: (raw/[^\]\s,;]+)", body)))
            it = {"id": "faq/" + slug, "kind": "faq", "title": q.strip(), "description": "", "snippet": plain[:300], "concept": "", "labels": [],
                  "topics": [], "path": "wiki/faq.md", "n_new": len(re.findall("new interface", body, re.I)), "n_old": len(re.findall("old interface", body, re.I)),
                  "old_only": False, "conflict": False, "thin": False, "years": [], "mashlib": [], "sources": srcs,
                  "source_types": sorted({s.split("/")[1] for s in srcs}), "text": plain[:2000]}
            raw_items.append((it, body, "wiki/faq.md"))
    # relations
    links_out = defaultdict(set)
    for it, body, rel in raw_items:
        for l in re.findall(r"\]\(([^)\s#]+\.md)(?:#[^)]*)?\)", body):
            target = os.path.normpath(os.path.join(os.path.dirname(rel), l)).replace("\\", "/")
            tid = page_by_path.get(target)
            if tid and tid != it["id"]:
                links_out[it["id"]].add(tid)
    links_in = defaultdict(set)
    for a, outs in links_out.items():
        for b in outs:
            links_in[b].add(a)
    by_id = {it["id"]: it for it, _, _ in raw_items}
    # known-issue matching by concept labels (approximate)
    ki = (ROOT / "wiki" / "known-issues.md").read_text(encoding="utf-8") if (ROOT / "wiki" / "known-issues.md").exists() else ""
    bullets = [b[2:].strip() for b in ki.splitlines() if b.startswith("- ")]
    for it, body, rel in raw_items:
        outs = sorted(links_out[it["id"]]); ins = sorted(links_in[it["id"]])
        it["out"], it["in"] = outs, ins
        if it["kind"] != "concept":
            tops = set()
            for o in outs:
                oc = by_id[o]["concept"]
                if oc in N:
                    tops.update(ancestors(oc))
            it["topics"] = sorted(tops)
        labels = [l for l in it["labels"] if len(l) >= 5 or (l.isupper() and len(l) >= 3)]
        pats = [re.compile(r"(?<![\w-])" + re.escape(l) + r"(?![\w-])", re.I) for l in labels]
        it["issues"] = [re.sub(r"\[src: [^\]]+\]", "", b).strip() for b in bullets if pats and any(p.search(b) for p in pats)][:8] if it["kind"] == "concept" else []
        it["n_issues"] = len(it["issues"])
        items.append(it)
        bodies[it["id"]] = body
    return {"items": items, "taxonomy": {"roots": tax["roots"]}}, bodies


if __name__ == "__main__":
    write("taxonomy.json", taxonomy())
    write("vocabulary.json", vocabulary())
    write("sources.json", sources())
    write("findings.json", findings())
    write("glossary.json", glossary())
    write("wiki.json", wiki())
    _u, _b = user_index()
    write("user.json", _u)
    write("bodies.json", _b)
    meta = {"repo": "SolidOS/knowledge-base", "branch": "main"}
    write("meta.json", meta)
    print("wrote", OUT)
