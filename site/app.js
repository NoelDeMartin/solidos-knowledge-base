"use strict";
const D = {}; // loaded data
const BODIES = { p: null };
const $ = (s, r = document) => r.querySelector(s);
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

function h(tag, attrs = {}, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (k === "class") e.className = v;
    else if (k.startsWith("on")) e.addEventListener(k.slice(2), v);
    else if (v === true) e.setAttribute(k, "");
    else if (v !== false && v != null) e.setAttribute(k, v);
  }
  for (const c of kids.flat()) if (c != null && c !== false) e.append(c.nodeType ? c : document.createTextNode(c));
  return e;
}
// append that skips null/false and flattens arrays (DOM append would print "null")
const put = (p, ...kids) => { p.replaceChildren(); for (const c of kids.flat(2)) if (c != null && c !== false) p.append(c.nodeType ? c : document.createTextNode(c)); return p; };
const add = (p, ...kids) => { for (const c of kids.flat(2)) if (c != null && c !== false) p.append(c.nodeType ? c : document.createTextNode(c)); return p; };
const GH = () => `https://github.com/${D.meta.repo}`;
const blob = p => `${GH()}/blob/${D.meta.branch}/${p}`;

// inline markdown: `code`, [text](url), raw/... paths become links to GitHub
function md(text) {
  let s = esc(text);
  s = s.replace(/\*\*([^*]+)\*\*/g, (_, c) => `<b>${c}</b>`);
  s = s.replace(/`([^`]+)`/g, (_, c) => `<code>${c}</code>`);
  s = s.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (_, t, u) => `<a href="${/^https?:/.test(u) ? u : blob("wiki/" + u)}" target="_blank" rel="noopener">${t}</a>`);
  s = s.replace(/(^|[\s(>])((?:raw|wiki|config)\/[\w./%-]+[\w/])/g, (_, p, u) => `${p}<a href="${blob(u)}" target="_blank" rel="noopener">${u}</a>`);
  return s;
}
const mdEl = (tag, text, attrs) => { const e = h(tag, attrs); e.innerHTML = md(text); return e; };

/* ---------- routing ---------- */
const SUBTABS = { taxonomy: [["tree", "Tree"], ["findings", "Findings"], ["glossary", "Glossary"]], wiki: [["overview", "Overview"], ["known-issues", "Known issues"], ["log", "Log"]] };
function route() {
  const hash = location.hash || "#/";
  const parts = hash.slice(2).split("?")[0].split("/");
  if (["vocabulary", "taxonomy", "sources", "wiki"].includes(parts[0])) { location.replace("#/maintainer/" + hash.slice(2)); return; }  // old links
  const maint = parts[0] === "maintainer";
  document.body.dataset.mode = maint ? "maintainer" : "user";
  for (const a of document.querySelectorAll(".mode a")) a.classList.toggle("on", a.dataset.m === document.body.dataset.mode);
  const v = $("#view"); v.replaceChildren(); window.scrollTo(0, 0);
  { const ai = "AI-generated. These pages are written by AI agents from public SolidOS sources and have not been checked by a human. Every claim links to its source file: check it before you rely on it.";
    const human = {
      "taxonomy/tree": "Written and maintained by humans: this page displays config/taxonomy.ttl. The wiki pages it links to are AI-generated.",
      vocabulary: "Written and maintained by humans: this page displays config/vocab.ttl, config/shapes.ttl and the data in config/. Counts and the graph are computed from them.",
      sources: "Written and maintained by humans: this page displays config/sources.ttl. Counts are computed from it.",
    };
    const key = !maint ? "" : parts[1] === "taxonomy" ? "taxonomy/" + (parts[2] || "tree") : parts[1];
    $("#foot-text").textContent = human[key] || ai; }
  { const x = $("#foot-extra"), onWiki = maint && parts[1] === "wiki"; x.textContent = onWiki ? `${D.wiki.pages.filter(p => p.verified).length} of ${D.wiki.pages.length} wiki pages carry a human verification. ` : ""; }
  const subnav = $("#subnav");
  if (!maint) { subnav.hidden = true; return userRoute(v, parts, hash); }
  const [, sec = "taxonomy", sub = "", arg = ""] = parts;
  for (const a of document.querySelectorAll("#nav a")) a.classList.toggle("on", a.dataset.s === sec);
  const tabs = SUBTABS[sec]; subnav.hidden = !tabs;
  if (tabs) { subnav.replaceChildren(...tabs.map(([k, label]) => h("a", { href: `#/maintainer/${sec}/${k}`, class: k === (sub || tabs[0][0]) ? "on" : "" }, label))); }
  if (sec === "vocabulary") viewVocabulary(v);
  else if (sec === "sources") viewSources(v, sub);
  else if (sec === "wiki") viewWiki(v, sub || "overview");
  else if (sec === "taxonomy") {
    if (sub === "findings") viewFindings(v);
    else if (sub === "glossary") viewGlossary(v);
    else viewTree(v, decodeURIComponent(arg));
  } else v.append(h("p", { class: "pad" }, "Unknown view."));
}

/* ---------- vocabulary class graph ---------- */
function vocabGraph(G) {
  const NS = "http://www.w3.org/2000/svg", W = 1100, H = 610;
  const el = (tag, a, p) => { const e = document.createElementNS(NS, tag); for (const k in a) e.setAttribute(k, a[k]); p && p.appendChild(e); return e; };
  const subtitle = n => (n.kind === "system" ? n.comment : n.defined_here ? "defined here" : "reused") + (n.instances ? ` · ${n.instances}` : "");
  const nodes = G.nodes.map(n => ({ ...n, w: Math.max(150, n.label.length * 8.6 + 30, subtitle(n).length * 7.4 + 30), h: 62 }));
  const idx = Object.fromEntries(nodes.map((n, i) => [n.id, i]));
  // fixed layout for the known classes; anything new goes on a circle
  const POS = { "wiki page": [520, 70], "raw file": [930, 70], "skos:Concept": [520, 300], "skos:ConceptScheme": [930, 300], "wiki:Source": [130, 540], "rdfs:Resource": [570, 540] };
  nodes.forEach((n, i) => { const p = POS[n.id]; if (p) { n.x = p[0]; n.y = p[1]; } else { const a = 2 * Math.PI * i / nodes.length; n.x = W / 2 + 350 * Math.cos(a); n.y = H / 2 + 220 * Math.sin(a); } });
  const svg = el("svg", { viewBox: `0 0 ${W} ${H}`, width: "100%", class: "vgraph" });
  const defs = el("defs", {}, svg);
  for (const [id, cls] of [["arr-rdf", "rdf"], ["arr-sys", "sys"]]) { const m = el("marker", { id, viewBox: "0 0 10 10", refX: 9, refY: 5, markerWidth: 8, markerHeight: 8, orient: "auto-start-reverse" }, defs); el("path", { d: "M0 0L10 5L0 10z", class: "arrow " + cls }, m); }
  // border point of a node's rectangle towards (tx, ty)
  const edgePt = (n, tx, ty) => { const dx = tx - n.x, dy = ty - n.y, sx = (n.w / 2) / Math.abs(dx || 1e-6), sy = (n.h / 2) / Math.abs(dy || 1e-6), s = Math.min(sx, sy); return [n.x + dx * s, n.y + dy * s]; };
  const pairSeen = {};
  const tips = [];
  for (const e of G.edges) {
    const a = nodes[idx[e.from]], b = nodes[idx[e.to]], sys = e.kind === "system", cls = sys ? "sys" : "rdf";
    const key = [e.from, e.to].sort().join("|"); const k = pairSeen[key] = (pairSeen[key] || 0) + 1;
    const label = e.label + (e.count ? ` · ${e.count}` : "");
    let lx, ly;
    if (a === b) {
      const x = a.x - a.w / 2, y = a.y, r = 46 + 14 * (k - 1);
      el("path", { d: `M${x} ${y - 14} C${x - r * 1.9} ${y - r - 20}, ${x - r * 1.9} ${y + r + 20}, ${x} ${y + 14}`, class: "edge " + cls, "marker-end": `url(#arr-${cls})` }, svg);
      lx = x - r * 1.45 - 4; ly = y - 4;
      tips.push([lx, ly, label, cls, "end"]); continue;
    } else {
      const OFFS = [0, 55, -55, 110, -110], off = OFFS[(k - 1) % OFFS.length];
      const c1 = e.from < e.to ? a : b, c2 = e.from < e.to ? b : a;   // canonical direction so offsets stay on one side
      const mx = (a.x + b.x) / 2, my = (a.y + b.y) / 2, dx = c2.x - c1.x, dy = c2.y - c1.y, d = Math.sqrt(dx * dx + dy * dy) || 1;
      const cx = mx - dy / d * off, cy = my + dx / d * off;
      const [x1, y1] = edgePt(a, cx, cy), [x2, y2] = edgePt(b, cx, cy);
      el("path", { d: `M${x1} ${y1} Q${cx} ${cy} ${x2} ${y2}`, class: "edge " + cls, "marker-end": `url(#arr-${cls})` }, svg);
      lx = (x1 + 2 * cx + x2) / 4; ly = (y1 + 2 * cy + y2) / 4 - 5;
    }
    tips.push([lx, ly, label, cls]);
  }
  for (const [lx, ly, label, cls, anchor] of tips) { const t = el("text", { x: lx, y: ly, class: "elabel " + cls, "text-anchor": anchor || "middle" }, svg); t.textContent = label; }
  for (const n of nodes) {
    const g = el("g", { class: "vnode " + (n.kind === "system" ? "sys" : n.defined_here ? "here" : "ext"), transform: `translate(${n.x - n.w / 2},${n.y - n.h / 2})` }, svg);
    el("rect", { width: n.w, height: n.h, rx: 10 }, g);
    const t1 = el("text", { x: n.w / 2, y: 26, "text-anchor": "middle", class: "vt" }, g); t1.textContent = n.label;
    const t2 = el("text", { x: n.w / 2, y: 47, "text-anchor": "middle", class: "vs" }, g);
    t2.textContent = subtitle(n);
    const ti = el("title", {}, g); ti.textContent = `${n.label}\n${t2.textContent}`;
  }
  const lg = h("div", { class: "legend", style: "margin-top:8px" },
    h("span", {}, h("span", { class: "sw here" }), "class defined in vocab.ttl"), h("span", {}, h("span", { class: "sw ext" }), "class reused from another vocabulary"),
    h("span", {}, h("span", { class: "sw sys" }), "outside RDF (frontmatter, files)"), h("span", {}, "solid edge = property in the Turtle data; dashed = link kept in page frontmatter; number = triples or pages"));
  return h("div", { class: "card" }, h("h2", {}, "Class graph"),
    h("p", { class: "muted" }, "Nodes are classes, edges are properties whose value is another resource, counted from config/sources.ttl and config/taxonomy.ttl. The vocabulary itself declares no properties between classes, so these relations come from the data. Datatype properties (title, label, schedule, …) are listed on the cards below."), svg, lg);
}

/* ---------- vocabulary ---------- */
function viewVocabulary(v) {
  const V = D.vocabulary, o = V.ontology;
  const c = h("div", { class: "content" });
  c.append(h("div", { class: "card" },
    h("h2", {}, o.label || "Vocabulary"),
    h("div", { class: "muted" }, `version ${o.version || "n/a"} · ${V.defined.length} terms defined in config/vocab.ttl`),
    mdEl("p", o.comment || ""),
    h("p", { class: "muted" }, "Cards show every property used on instances of a class in the data, with how many instances use it, the SHACL cardinality or datatype, and whether the term is defined by this vocabulary or reused from another (skos, dcterms, foaf, owl).")));
  c.append(vocabGraph(V.graph));
  const cols = h("div", { class: "cols" });
  for (const cl of V.classes) {
    const card = h("div", { class: "card" });
    add(card, h("h2", {}, h("code", {}, cl.term)),
      h("div", { class: "muted" }, `${cl.instances} instances · `, cl.defined_here ? h("span", { class: "tag", style: "background:var(--cur)" }, "defined here") : h("span", { class: "tag" }, "reused")),
      cl.comment ? h("p", {}, cl.comment) : null);
    const t = h("table", {}, h("tr", {}, ...["property", "used by", "constraint"].map(x => h("th", {}, x))));
    for (const p of cl.properties) {
      const k = p.constraint, cons = [];
      if (k.minCount != null || k.maxCount != null) cons.push(`${k.minCount ?? 0}..${k.maxCount ?? "n"}`);
      if (k.datatype) cons.push(k.datatype);
      if (k.severity) cons.push(k.severity);
      const pct = Math.round(100 * p.used_by / Math.max(cl.instances, 1));
      const vals = Object.entries(p.values || {}).sort((a, b) => b[1] - a[1]);
      t.append(h("tr", {},
        h("td", {}, h("code", {}, p.property), " ", p.defined_here ? h("span", { class: "tag", style: "background:var(--cur)" }, "here") : null,
          p.label ? h("div", { class: "muted" }, p.label) : null,
          vals.length ? h("div", {}, ...vals.map(([val, n]) => h("span", { class: "chip" }, `${val} · ${n}`))) : null),
        h("td", {}, h("span", { class: "meter" }, h("i", { style: `width:${Math.min(pct, 100)}%` })), `${p.used_by}`),
        h("td", {}, cons.join(", ") || h("span", { class: "muted" }, "none"))));
    }
    card.append(t); cols.append(card);
  }
  c.append(cols);
  const def = h("div", { class: "card" }, h("h2", {}, "Terms defined in config/vocab.ttl"));
  const dt = h("table", {}, h("tr", {}, ...["term", "kind", "label", "comment", "range"].map(x => h("th", {}, x))));
  for (const d of V.defined) dt.append(h("tr", {}, h("td", {}, h("code", {}, d.term)), h("td", {}, d.kind), h("td", {}, d.label), h("td", {}, d.comment), h("td", {}, d.range)));
  def.append(dt); c.append(def);
  const sh = h("div", { class: "card" }, h("h2", {}, "Extra SHACL-SPARQL constraints"), h("p", { class: "muted" }, "Rules beyond cardinality and datatype, from config/shapes.ttl."));
  for (const s of V.sparql_constraints) sh.append(h("p", {}, h("span", { class: "tag", style: "background:var(--warn)" }, s.severity), " ", h("code", {}, s.class), " ", s.message.replace(/\{\?(\w+)\}/g, "‹$1›")));
  c.append(sh); v.append(c);
}

/* ---------- taxonomy tree ---------- */
function viewTree(v, initial) {
  const T = D.taxonomy, N = T.nodes, NS = "http://www.w3.org/2000/svg";
  const collapsed = new Set(); let sel = initial && N[initial] ? initial : null, hits = null;
  const RH = 34, CW = 290, PAD = 24;
  const q = h("input", { placeholder: "Search label, altLabel, definition…", style: "width:340px" });
  const bar = h("div", { class: "bar" }, q,
    h("button", { onclick: () => { collapsed.clear(); draw(); } }, "Expand all"),
    h("button", { onclick: () => { collapsed.clear(); Object.values(N).forEach(n => { if (n.parents.length && n.children.length) collapsed.add(n.id); }); draw(); } }, "Collapse to level 1"),
    h("span", { class: "legend" },
      h("span", {}, h("span", { class: "dot", style: "background:var(--cur)" }), "in taxonomy"),
      h("span", {}, h("span", { class: "dot", style: "background:var(--prop)" }), "proposed"),
      h("span", {}, "filled = collapsed"), h("span", {}, `${Object.keys(N).length} concepts`)));
  const svg = document.createElementNS(NS, "svg");
  const side = h("aside", { class: "side" }, h("p", { class: "muted" }, "Click a concept to see its definition, labels, parent, children and wiki page. Click a circle to collapse or expand its branch."));
  v.append(bar, h("div", { class: "split" }, h("div", { id: "wrap" }, svg), side));
  const el = (t, a, p) => { const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); p && p.appendChild(e); return e; };
  const count = id => N[id].children.reduce((s, c) => s + 1 + count(c), 0);
  function draw() {
    svg.replaceChildren(); let row = 0, maxD = 0; const pos = {};
    function lay(id, d) {
      maxD = Math.max(maxD, d); const n = N[id], kids = collapsed.has(id) ? [] : n.children;
      if (!kids.length) { pos[id] = { d, y: row++ }; return; }
      kids.forEach(c => lay(c, d + 1)); pos[id] = { d, y: (pos[kids[0]].y + pos[kids[kids.length - 1]].y) / 2 };
    }
    T.roots.forEach(r => lay(r, 0));
    svg.setAttribute("width", PAD * 2 + (maxD + 1) * CW + 120); svg.setAttribute("height", PAD * 2 + row * RH);
    const X = d => PAD + d * CW, Y = y => PAD + y * RH + RH / 2;
    for (const id in pos) { if (collapsed.has(id)) continue; for (const c of N[id].children) { const a = pos[id], b = pos[c];
      el("path", { class: "l", d: `M${X(a.d)} ${Y(a.y)}C${X(a.d) + CW / 2} ${Y(a.y)},${X(b.d) - CW / 2} ${Y(b.y)},${X(b.d)} ${Y(b.y)}` }, svg); } }
    for (const id in pos) {
      const n = N[id], p = pos[id];
      const g = el("g", { class: "node " + (n.proposed ? "prop" : "cur") + (collapsed.has(id) ? " coll" : "") + (sel === id ? " sel" : "") + (hits && hits.has(id) ? " hit" : "") + (hits && !hits.has(id) ? " dim" : ""), transform: `translate(${X(p.d)},${Y(p.y)})` }, svg);
      const c = el("circle", { r: 6 }, g);
      c.addEventListener("click", e => { e.stopPropagation(); if (n.children.length) { collapsed.has(id) ? collapsed.delete(id) : collapsed.add(id); draw(); } });
      const t = el("text", { x: 11, y: 6 }, g); t.textContent = n.label; t.addEventListener("click", () => select(id));
      if (collapsed.has(id)) { const k = el("text", { x: 11 + n.label.length * 9.6 + 6, y: 6, class: "cnt" }, g); k.textContent = "+" + count(id); }
    }
  }
  function chips(ids) { return ids.length ? ids.map(i => h("span", { class: "chip click", onclick: () => select(i) }, N[i].label)) : "—"; }
  function select(id) {
    sel = id; const n = N[id]; const path = []; let c = id;
    while (N[c] && N[c].parents.length) { c = N[c].parents[0]; path.unshift(c); }
    const crumbs = path.length ? path.flatMap((i, k) => [k ? " › " : "", h("span", { class: "chip click", onclick: () => select(i) }, N[i].label)]) : ["root"];
    put(side,
      h("h2", {}, n.label), h("div", { class: "id" }, "tax:" + n.id),
      h("p", {}, h("span", { class: "tag", style: `background:var(--${n.proposed ? "prop" : "cur"})` }, n.proposed ? "proposed" : "in taxonomy")),
      h("div", { class: "h3" }, "Path"), h("div", {}, ...crumbs),
      h("div", { class: "h3" }, "Definition"), h("div", {}, n.def || h("i", { class: "muted" }, "none")),
      h("div", { class: "h3" }, "Alt labels"), h("div", {}, ...(n.alt.length ? n.alt.map(a => h("span", { class: "chip" }, a)) : ["—"])),
      h("div", { class: "h3" }, "Broader"), h("div", {}, ...[].concat(chips(n.parents))),
      h("div", { class: "h3" }, `Narrower (${n.children.length})`), h("div", {}, ...[].concat(chips(n.children))),
      n.note ? [h("div", { class: "h3" }, "Scope note"), h("div", {}, n.note)] : null,
      n.source.length ? [h("div", { class: "h3" }, "Taxonomy source"), ...n.source.map(s => h("div", {}, h("a", { href: s, target: "_blank", rel: "noopener" }, s)))] : null,
      h("div", { class: "h3" }, "Wiki page"),
      n.page ? h("a", { href: blob(n.page), target: "_blank", rel: "noopener" }, n.page) : h("span", { class: "muted" }, "no concept page"));
    draw();
  }
  q.addEventListener("input", () => {
    const s = q.value.trim().toLowerCase();
    if (!s) { hits = null; draw(); return; }
    hits = new Set(Object.values(N).filter(n => (n.label + " " + n.alt.join(" ") + " " + n.def).toLowerCase().includes(s)).map(n => n.id));
    hits.forEach(id => { let c = id; while (N[c].parents.length) { c = N[c].parents[0]; collapsed.delete(c); } }); draw();
  });
  if (sel) select(sel); else draw();
}

/* ---------- findings ---------- */
function viewFindings(v) {
  const c = h("div", { class: "content" });
  const docs = D.findings.documents;
  c.append(h("div", { class: "card" }, h("h2", {}, "Raw concept candidates and disputed taxonomy findings"),
    h("p", { class: "muted" }, "From the local drafts in reports/proposals/ written by the ingest. They are not PRs. Each item would become its own propose-concept or wiki-dispute PR. Check each passage before opening one.")));
  const f = h("input", { placeholder: "Filter rows and bullets…", style: "width:260px" });
  c.append(h("div", { class: "bar", style: "padding:0 0 10px;border:0" }, f));
  const blocks = [];
  for (const d of docs) {
    const card = h("div", { class: "card" }, h("h2", {}, d.title), h("div", { class: "muted" }, h("a", { href: blob(d.file), target: "_blank", rel: "noopener" }, d.file)));
    for (const s of d.sections) {
      if (s.heading) card.append(mdEl("h3", s.heading));
      for (const p of s.paragraphs) card.append(mdEl("p", p));
      for (const tb of s.tables) {
        const t = h("table", {}, h("tr", {}, ...tb.header.map(x => h("th", {}, x))));
        for (const r of tb.rows) { const tr = h("tr", { "data-f": r.join(" ").toLowerCase() }); r.forEach(cell => { const td = h("td"); td.innerHTML = md(cell); tr.append(td); }); t.append(tr); blocks.push(tr); }
        card.append(t);
      }
      if (s.bullets.length) { const ul = h("ul"); for (const b of s.bullets) { const li = mdEl("li", b, { "data-f": b.toLowerCase() }); ul.append(li); blocks.push(li); } card.append(ul); }
    }
    c.append(card);
  }
  if (!docs.length) c.append(h("p", { class: "muted" }, "No proposal drafts found."));
  f.addEventListener("input", () => { const s = f.value.trim().toLowerCase(); blocks.forEach(b => b.hidden = !!s && !b.dataset.f.includes(s)); });
  v.append(c);
}

/* ---------- glossary ---------- */
function viewGlossary(v) {
  const E = D.glossary.entries, N = D.taxonomy.nodes;
  const byPage = {}; Object.values(N).forEach(n => { if (n.page) byPage["wiki/" + n.page.split("wiki/")[1]] = n; });
  const c = h("div", { class: "content" });
  const f = h("input", { placeholder: "Search term, old name or description…", style: "width:300px" });
  c.append(h("div", { class: "card" }, h("h2", {}, "Glossary"), h("p", { class: "muted" }, `${E.length} terms from wiki/glossary.md with the alternative labels of the taxonomy.`), f));
  const list = h("div", { class: "card" }); c.append(list);
  const rows = E.map(e => {
    const n = byPage[e.page];
    return { e, el: h("div", { class: "gl", "data-f": (e.term + " " + e.alt.join(" ") + " " + e.description).toLowerCase() },
      h("b", {}, e.term), " ",
      n ? h("a", { class: "chip", href: `#/maintainer/taxonomy/tree/${encodeURIComponent(n.id)}` }, "show in tree") : null,
      h("a", { class: "chip", href: blob(e.page), target: "_blank", rel: "noopener" }, "wiki page"),
      h("div", {}, ...e.alt.map(a => h("span", { class: "chip" }, a))), h("div", { class: "muted" }, e.description)) };
  });
  rows.forEach(r => list.append(r.el));
  f.addEventListener("input", () => { const s = f.value.trim().toLowerCase(); rows.forEach(r => r.el.hidden = !!s && !r.el.dataset.f.includes(s)); });
  v.append(c);
}

/* ---------- sources ---------- */
function viewSources(v) {
  const S = D.sources.sources.map(x => ({ ...x, ingested: x.last_ingested ? "ingested" : "never ingested" })), filt = { type: null, schedule: null, authority: null, ingested: null }; let open = null;
  const c = h("div", { class: "content" });
  c.append(h("div", { class: "card" }, h("h2", {}, "Sources"),
    h("p", { class: "muted" }, `${S.length} sources from config/sources.ttl. Click a bar to filter. "Last ingested" is the date an ingest last read the source's raw files into the wiki (wiki:lastIngested); sources without one have never been ingested. The update schedule cannot be changed here: choosing a new value opens a pre-filled GitHub issue so a maintainer applies it by hand.`)));
  const charts = h("div", { class: "srcfacets" }); const tableCard = h("div", { class: "card" }); const detail = h("div", { class: "card detail" }, h("p", { class: "muted" }, "Select a source in the list to see its details here."));
  tableCard.classList.add("srctable");
  c.append(h("div", { class: "srcgrid" }, charts, tableCard), detail); v.append(c);
  const q = h("input", { placeholder: "Search sources…", style: "width:240px" }); q.addEventListener("input", renderTable);
  const visible = () => { const s = q.value.trim().toLowerCase(); return S.filter(x => (!filt.type || x.type === filt.type) && (!filt.schedule || x.schedule === filt.schedule) && (!filt.authority || x.authority === filt.authority) && (!filt.ingested || x.ingested === filt.ingested) && (!s || (x.title + x.description + x.id + x.url).toLowerCase().includes(s))); };
  function chart(title, key) {
    const cnt = {}; S.forEach(x => cnt[x[key]] = (cnt[x[key]] || 0) + 1);
    const max = Math.max(...Object.values(cnt)); const g = h("div", { class: "hbars" });
    for (const [k, n] of Object.entries(cnt).sort((a, b) => b[1] - a[1])) {
      g.append(h("span", { class: "l" + (filt[key] === k ? " on" : ""), onclick: () => { filt[key] = filt[key] === k ? null : k; renderCharts(); renderTable(); } }, k || "(none)"),
        h("span", { class: "b" }, h("i", { style: `width:${100 * n / max}%` })), h("span", {}, n));
    }
    return h("div", { class: "card", style: "margin:0 0 12px" }, h("h3", { style: "margin-top:0" }, title), g);
  }
  function renderCharts() { charts.replaceChildren(chart("By type", "type"), chart("By update schedule", "schedule"), chart("By ingestion", "ingested"), chart("By authority", "authority")); }
  function renderTable() {
    const rows = visible(); const t = h("table", {}, h("tr", {}, ...["Source", "Type", "Schedule", "Last ingested", "Modified"].map(x => h("th", {}, x))));
    for (const x of rows) t.append(h("tr", { class: "row" + (open === x.id ? " on" : ""), onclick: () => { open = x.id; renderDetail(x); renderTable(); detail.scrollIntoView({ behavior: "smooth", block: "start" }); } },
      h("td", {}, x.title, h("div", { class: "muted" }, x.id)), h("td", {}, x.type), h("td", {}, x.schedule), h("td", {}, x.last_ingested || h("span", { class: "warn" }, "never")), h("td", {}, x.modified)));
    const sc = tableCard.querySelector(".scrollin"), top = sc ? sc.scrollTop : 0;
    tableCard.replaceChildren(h("div", { class: "scrollin" }, h("div", { class: "bar", style: "padding:0 0 10px;border:0" }, q, h("span", { class: "muted" }, `${rows.length} of ${S.length}`)), t));
    tableCard.querySelector(".scrollin").scrollTop = top;
  }
  function renderDetail(x) {
    const sel = h("select", {}, ...D.sources.schedules.map(s => h("option", { value: s, selected: s === x.schedule }, s)));
    const reason = h("textarea", { rows: 3, style: "width:100%", placeholder: "Why change the schedule? (optional)" });
    const go = h("button", { class: "primary", onclick: () => {
      if (sel.value === x.schedule) { note.textContent = "Pick a different schedule first."; return; }
      const u = new URL(`${GH()}/issues/new`);
      u.searchParams.set("template", "change-update-schedule.yml");
      u.searchParams.set("title", `Change update schedule: ${x.id} to ${sel.value}`);
      u.searchParams.set("source", x.id); u.searchParams.set("current", x.schedule); u.searchParams.set("requested", sel.value);
      if (reason.value.trim()) u.searchParams.set("reason", reason.value.trim());
      window.open(u.toString(), "_blank", "noopener");
    } }, "Open GitHub issue");
    const note = h("div", { class: "warn" });
    const extra = Object.entries(x.extra);
    put(detail, h("h2", {}, x.title), h("div", { class: "id muted" }, "source:" + x.id), h("p", {}, x.description),
      h("div", { class: "h3" }, "Details"),
      h("div", {}, h("span", { class: "chip" }, x.type), h("span", { class: "chip" }, x.authority), h("span", { class: "chip" }, "publisher: " + x.publisher), h("span", { class: "chip" }, "modified " + x.modified), h("span", { class: "chip" }, x.last_ingested ? "last ingested " + x.last_ingested : "never ingested")),
      h("div", { class: "h3" }, "Links"),
      h("div", {}, x.url ? h("a", { href: x.url, target: "_blank", rel: "noopener" }, x.url) : "—"),
      x.page && x.page !== x.url ? h("div", {}, h("a", { href: x.page, target: "_blank", rel: "noopener" }, x.page)) : null,
      extra.length ? [h("div", { class: "h3" }, "Other properties"), ...extra.map(([k, val]) => h("div", {}, h("code", {}, k), " ", val))] : null,
      h("div", { class: "h3" }, "Update schedule"),
      h("div", {}, "Now: ", h("b", {}, x.schedule), ". Request: ", sel), h("div", { style: "margin-top:6px" }, reason), h("div", { style: "margin-top:6px" }, go), note,
      h("p", { class: "muted" }, "Opens a pre-filled issue in a new tab. Nothing is changed until a maintainer edits config/sources.ttl."));
  }
  renderCharts(); renderTable();
}

/* ---------- wiki ---------- */
function miniMd(text) {
  // headings, nested bullets (by indentation), paragraphs; inline via md()
  const root = h("div", { class: "md" }); const stack = [{ ul: null, indent: -1 }]; let p = null;
  const closeAll = () => { stack.length = 1; stack[0].ul = null; };
  for (const raw of text.split("\n")) {
    const m = raw.match(/^(\s*)- (.*)$/), hd = raw.match(/^(#{1,3}) (.*)$/);
    if (hd) { closeAll(); root.append(mdEl("h" + hd[1].length, hd[2])); continue; }
    if (m) {
      const ind = m[1].length; while (stack.length > 1 && stack[stack.length - 1].indent >= ind + 1 && stack[stack.length - 1].indent > ind) stack.pop();
      let top = stack[stack.length - 1];
      if (!top.ul || top.indent < ind) { const ul = h("ul"); (top.li || root).append(ul); top = { ul, indent: ind, li: null }; stack.push(top); }
      else if (top.indent > ind) { stack.pop(); top = stack[stack.length - 1]; }
      const li = mdEl("li", m[2]); top.ul.append(li); top.li = li; continue;
    }
    if (!raw.trim()) { closeAll(); continue; }
    closeAll(); root.append(mdEl("p", raw.trim()));
  }
  return root;
}
function viewWiki(v, sub) {
  const W = D.wiki, c = h("div", { class: "content" });
  if (sub === "known-issues") { c.append(h("div", { class: "card" }, h("p", { class: "muted" }, "Rendered from wiki/known-issues.md (", h("a", { href: blob("wiki/known-issues.md"), target: "_blank", rel: "noopener" }, "source"), ")."), miniMd(W.known_issues))); v.append(c); return; }
  if (sub === "log") { c.append(h("div", { class: "card" }, h("p", { class: "muted" }, "Rendered from wiki/log.md, newest first (", h("a", { href: blob("wiki/log.md"), target: "_blank", rel: "noopener" }, "source"), ")."), miniMd(W.log))); v.append(c); return; }
  const count = (arr, f) => { const m = {}; arr.forEach(x => { const k = f(x) || "(none)"; m[k] = (m[k] || 0) + 1; }); return Object.entries(m).sort((a, b) => b[1] - a[1]); };
  const bars = (title, entries, note) => { const max = Math.max(...entries.map(e => e[1]), 1), g = h("div", { class: "hbars" });
    entries.forEach(([k, n]) => g.append(h("span", {}, k), h("span", { class: "b" }, h("i", { style: `width:${100 * n / max}%` })), h("span", {}, n)));
    return h("div", { class: "card" }, h("h3", { style: "margin-top:0" }, title), g, note ? h("p", { class: "muted" }, note) : null); };
  const nIssues = (W.known_issues.match(/^- /gm) || []).length, nLog = (W.log.match(/^## /gm) || []).length;
  const cited = W.raw.filter(r => r.cited).length;
  c.append(h("div", { class: "card" }, h("h2", {}, "LLM wiki overview"), h("p", { class: "muted" }, `Built ${W.generated} from wiki/ and raw/.`),
    h("div", { class: "stat" }, ...[[W.pages.length, "wiki pages"], [W.raw.length, "raw files"], [`${cited}/${W.raw.length}`, "raw files cited"], [nIssues, "known-issue items"], [nLog, "log dates"], [W.pages.filter(p => p.stale).length, "past stale_after"]].map(([n, l]) => h("div", {}, h("b", {}, n), l)))));
  const cols = h("div", { class: "cols" });
  cols.append(bars("Raw resources by type", count(W.raw, r => r.folder), "Top folder of raw/. Docs are repository READMEs, specs and guides; blog and meetings come from the project Pod."),
    bars("Raw resources by format", count(W.raw, r => r.ext)),
    bars("Meetings by year", count(W.raw.filter(r => r.folder === "meetings"), r => (r.path.match(/(\d{4})_/) || [])[1]).sort()),
    bars("Docs by repository", count(W.raw.filter(r => r.folder === "docs"), r => r.path.split("/")[2])),
    bars("Wiki pages by kind", count(W.pages, p => p.kind)),
    bars("Wiki pages by type", count(W.pages, p => p.type), "The type frontmatter key; pages without frontmatter are the README, FAQ, glossary and known-issues files."),
    bars("Wiki pages by status", count(W.pages, p => p.status || "(none)")),
    bars("Written by", count(W.pages.filter(p => p.generated_by), p => p.generated_by)));
  c.append(cols);
  const cov = h("div", { class: "card" }, h("h3", { style: "margin-top:0" }, "Raw files cited by at least one page"), h("p", { class: "muted" }, "A raw file counts as cited when it is in the sources list of some wiki page."));
  const g = h("table", {}, h("tr", {}, ...["Folder", "Files", "Cited", ""].map(x => h("th", {}, x))));
  for (const [f, n] of count(W.raw, r => r.folder)) { const k = W.raw.filter(r => r.folder === f && r.cited).length;
    g.append(h("tr", {}, h("td", {}, f), h("td", {}, n), h("td", {}, k), h("td", {}, h("span", { class: "meter" }, h("i", { style: `width:${100 * k / n}%` })), `${Math.round(100 * k / n)}%`))); }
  cov.append(g); c.append(cov); v.append(c);
}

/* ---------- user view: faceted search ---------- */
const KIND_LABEL = { concept: "Concept", overview: "Overview", digest: "Meeting digest", faq: "FAQ" };
const SRC_LABEL = { docs: "Repository docs", meetings: "Team meetings", blog: "Blog posts", releases: "Releases", "user-guide-legacy": "Legacy user guide" };
const ALL_KINDS = ["concept", "faq", "overview", "digest"];
let UX = null;

function userInit() {
  if (UX) return UX;
  const items = D.user.items, N = D.taxonomy.nodes;
  const norm = s => String(s || "").toLowerCase().replace(/[-_/]+/g, " ").replace(/[^\p{L}\p{N} .]/gu, " ").replace(/\s+/g, " ").trim();
  const byId = {}, byPath = {}, byConcept = {};
  items.forEach(it => {
    byId[it.id] = it; byPath[it.path] = it.id; if (it.kind === "concept" && it.concept) byConcept[it.concept] = it;
    it._labels = it.labels.map(norm); it._joined = it._labels.map(l => l.replace(/ /g, ""));
    it._title = norm(it.title); it._desc = norm(it.description + " " + it.snippet); it._text = norm(it.text);
  });
  const faqPath = "wiki/faq.md";
  items.filter(i => i.kind === "faq").forEach(i => { byPath[faqPath] = byPath[faqPath] || i.id; });
  const topicCount = {};
  const years = items.flatMap(i => i.years);
  UX = { items, byId, byPath, byConcept, norm, N, minYear: Math.min(...years), maxYear: Math.max(...years) };
  return UX;
}

function readState(hash) {
  const q = new URLSearchParams((hash.split("?")[1] || ""));
  const kinds = new Set(q.get("kind") ? q.get("kind").split(",") : ALL_KINDS);
  return {
    q: q.get("q") || "", kinds, topic: q.get("topic") || "", srcs: new Set((q.get("src") || "").split(",").filter(Boolean)),
    conflict: q.get("conflict") === "1", issues: q.get("issues") === "1", thin: q.get("thin") === "1",
    from: +q.get("from") || 0, to: +q.get("to") || 0, mashlib: new Set((q.get("mashlib") || "").split(",").filter(Boolean)),
    old: q.get("old") === "1", kindExplicit: !!q.get("kind"),
  };
}
function stateToHash(s) {
  const p = new URLSearchParams();
  if (s.q) p.set("q", s.q);
  if (s.kindExplicit) p.set("kind", [...s.kinds].join(",")); if (s.topic) p.set("topic", s.topic);
  if (s.srcs.size) p.set("src", [...s.srcs].join(",")); if (s.conflict) p.set("conflict", "1"); if (s.issues) p.set("issues", "1"); if (s.thin) p.set("thin", "1");
  if (s.from) p.set("from", s.from); if (s.to) p.set("to", s.to); if (s.mashlib.size) p.set("mashlib", [...s.mashlib].join(",")); if (s.old) p.set("old", "1");
  return "#/search?" + p.toString();
}

function score(it, tokens, joinedQ) {
  let total = 0;
  for (const t of tokens) {
    const vars = [t, t.replace(/s$/, "")].filter(x => x.length > 1);
    let best = 0;
    for (const x of vars) {
      if (it._labels.includes(x)) best = Math.max(best, 60);
      else if (it._labels.some(l => l.includes(x))) best = Math.max(best, 30);
      if (it._title.includes(x)) best = Math.max(best, 25);
      if (it._desc.includes(x)) best = Math.max(best, 10);
      if (it._text.includes(x)) best = Math.max(best, 3);
    }
    if (!best) return 0; total += best;
  }
  if (joinedQ.length > 3 && it._joined.some(l => l === joinedQ)) total += 80;
  return total + (it.kind === "concept" ? 1 : 0);
}

function passes(it, s, except) {
  if (except !== "kind" && !s.kinds.has(it.kind)) return false;
  if (except !== "topic" && s.topic && !it.topics.includes(s.topic)) return false;
  if (except !== "src" && s.srcs.size && !it.source_types.some(x => s.srcs.has(x))) return false;
  if (except !== "caveat") { if (s.conflict && !it.conflict) return false; if (s.issues && !it.n_issues) return false; if (s.thin && !it.thin) return false; }
  if (except !== "year" && (s.from || s.to)) { if (!it.years.length) return false; if (s.from && it.years[1] < s.from) return false; if (s.to && it.years[0] > s.to) return false; }
  if (except !== "mashlib" && s.mashlib.size && !it.mashlib.some(m => s.mashlib.has(String(m)))) return false;
  if (!s.old && it.old_only) return false;
  return true;
}

function runSearch(s) {
  const X = userInit(), tokens = X.norm(s.q).split(" ").filter(Boolean), jq = X.norm(s.q).replace(/ /g, "");
  const scored = X.items.map(it => ({ it, sc: tokens.length ? score(it, tokens, jq) : 1 + it.in.length })).filter(r => r.sc > 0);
  return scored;
}

function userRoute(v, parts, hash) {
  userInit();
  if (parts[0] === "item") return viewItem(v, decodeURIComponent(parts.slice(1).join("/")), hash);
  if (parts[0] === "search") return viewResults(v, hash);
  return viewLanding(v);
}


function viewLanding(v) {
  const X = userInit(), s = readState(location.hash), go = o => { location.hash = stateToHash({ ...s, ...o }); };
  const inp = h("input", { class: "bigsearch", type: "search", placeholder: 'Try "delete a file", "mashlib", "sharing", "Your storage"', value: "" });
  const submit = () => go({ q: inp.value.trim(), topic: "", kindExplicit: false });
  inp.addEventListener("keydown", e => { if (e.key === "Enter") submit(); });
  const tiles = h("div", { class: "tiles" });
  function renderTiles() {
    const st = readState("#/");
    const ORDER = ["SolidOSApps", "SolidStandard", "SolidServer", "CI", "Topics"];
    tiles.replaceChildren(...[...D.taxonomy.roots].sort((a, b) => ORDER.indexOf(a) - ORDER.indexOf(b)).map(r => {
      const n = X.N[r], c = X.items.filter(i => i.topics.includes(r) && st.kinds.has(i.kind) && !i.old_only).length;
      return h("a", { class: "tile", href: stateToHash({ ...st, topic: r, q: "", kindExplicit: false }) }, h("b", {}, n.label), h("span", { class: "muted" }, n.def || ""), h("span", { class: "chip" }, c + " pages"));
    }));
  }
  renderTiles();
  v.append(h("div", { class: "content" },
    h("div", { class: "hero" }, h("h2", {}, "Find your way around SolidOS"),
      h("p", { class: "muted" }, "Search the concepts, overviews, meeting digests and FAQ built from the SolidOS docs, releases, blog posts and team notes. Old names are understood: \"Your storage\" finds the Storage menu item."),
      h("div", { class: "searchrow" }, inp, h("button", { class: "primary", onclick: submit }, "Search"))),
    h("div", { class: "twocol" },
      h("section", {}, h("h3", {}, "Start from a topic"), tiles),
      h("section", {}, h("h3", {}, "Common questions"), h("div", { class: "faqlist" }, ...X.items.filter(i => i.kind === "faq").map(f => h("a", { href: "#/item/" + f.id }, f.title)))))));
  inp.focus();
}

function viewResults(v, hash) {
  const X = userInit(), s = readState(hash), set = o => { location.hash = stateToHash({ ...s, ...o }); };
  const scored = runSearch(s);
  const res = scored.filter(r => passes(r.it, s)).sort((a, b) => b.sc - a.sc || a.it.title.localeCompare(b.it.title));
  const hiddenOld = scored.filter(r => r.it.old_only && passes({ ...r.it, old_only: false }, s)).length;
  const q = h("input", { type: "search", class: "bigsearch", value: s.q, placeholder: "Search…" });
  q.addEventListener("keydown", e => { if (e.key === "Enter") set({ q: q.value.trim() }); });
  const oldToggle = h("label", { class: "oldtoggle" }, h("input", { type: "checkbox", checked: s.old, onchange: e => set({ old: e.target.checked }) }), " Also show old interface");
  const top = h("div", { class: "searchbar" }, q, h("button", { class: "primary", onclick: () => set({ q: q.value.trim() }) }, "Search"), oldToggle);

  const facetCount = (except, test) => scored.filter(r => passes(r.it, s, except) && test(r.it)).length;
  const group = (title, ...kids) => h("details", { class: "fgroup", open: true }, h("summary", {}, title), ...kids);
  const check = (label, n, checked, on) => h("label", { class: "fopt" + (n === 0 && !checked ? " zero" : "") }, h("input", { type: "checkbox", checked, onchange: e => on(e.target.checked) }), " " + label, h("span", { class: "n" }, n));

  // topic tree
  const cnt = id => facetCount("topic", i => i.topics.includes(id));
  function topicNode(id, depth) {
    const n = X.N[id], c = cnt(id); if (!c && s.topic !== id) return null;
    const kids = n.children.map(k => topicNode(k, depth + 1)).filter(Boolean);
    const open = depth < 1 || (s.topic && X.items.some(i => i.topics.includes(s.topic)) && isAnc(id, s.topic));
    const row = h("div", { class: "tnode" + (s.topic === id ? " on" : "") }, h("a", { href: stateToHash({ ...s, topic: s.topic === id ? "" : id }) }, n.label), h("span", { class: "n" }, c));
    if (!kids.length) return h("div", {}, row);
    return h("details", { open }, h("summary", {}, row), h("div", { class: "tkids" }, ...kids));
  }
  function isAnc(a, d) { let c = d; const seen = new Set(); while (c && !seen.has(c)) { if (c === a) return true; seen.add(c); c = (X.N[c] || {}).parents && X.N[c].parents[0]; } return false; }
  const kindTotals = k => facetCount("kind", i => i.kind === k);
  const facets = h("aside", { class: "facets" },
    group("Topic", s.topic ? h("div", {}, h("a", { href: stateToHash({ ...s, topic: "" }) }, "× clear topic")) : null, ...D.taxonomy.roots.map(r => topicNode(r, 0))),
    group("Kind of page", ...["concept", "faq", "overview", "digest"].map(k => check(KIND_LABEL[k], kindTotals(k), s.kinds.has(k), on => { const kk = new Set(s.kinds); on ? kk.add(k) : kk.delete(k); set({ kinds: kk, kindExplicit: true }); }))),
    group("Caveats", check("Conflict recorded", facetCount("caveat", i => i.conflict), s.conflict, on => set({ conflict: on })),
      check("Open items (may be related)", facetCount("caveat", i => i.n_issues > 0), s.issues, on => set({ issues: on })),
      check("Thinly sourced", facetCount("caveat", i => i.thin), s.thin, on => set({ thin: on }))),
    group("Source type", ...Object.keys(SRC_LABEL).map(k => check(SRC_LABEL[k], facetCount("src", i => i.source_types.includes(k)), s.srcs.has(k), on => { const ss = new Set(s.srcs); on ? ss.add(k) : ss.delete(k); set({ srcs: ss }); }))),
    group("Period (overviews and digests)", h("div", { class: "yr" },
      ...[["from", "From"], ["to", "To"]].map(([k, l]) => h("label", {}, l + " ", h("select", { onchange: e => set({ [k]: +e.target.value }) }, h("option", { value: 0 }, "any"),
        ...Array.from({ length: X.maxYear - X.minYear + 1 }, (_, i) => X.minYear + i).map(y => h("option", { value: y, selected: s[k] === y }, y))))))),
    group("mashlib line (overviews and digests)", ...[1, 2, 3].map(m => check(`mashlib ${m}.x`, facetCount("mashlib", i => i.mashlib.includes(m)), s.mashlib.has(String(m)), on => { const mm = new Set(s.mashlib); on ? mm.add(String(m)) : mm.delete(String(m)); set({ mashlib: mm }); }))));

  const list = h("div", { class: "results" });
  const active = [s.q && `"${s.q}"`, s.topic && X.N[s.topic].label].filter(Boolean).join(" in ");
  list.append(h("div", { class: "muted" }, `${res.length} result${res.length === 1 ? "" : "s"}${active ? " for " + active : ""}`,
    hiddenOld ? h("span", {}, " · ", h("a", { href: "#", onclick: e => { e.preventDefault(); set({ old: true }); } }, `${hiddenOld} more about the old interface only`)) : null));
  const qn = X.norm(s.q);
  for (const { it } of res.slice(0, 100)) {
    const aka = it.labels.slice(1).filter(l => !qn || X.norm(l).includes(qn.split(" ")[0])).slice(0, 4);
    const iface = it.n_new && it.n_old ? "new + old interface" : it.n_new ? "new interface" : it.n_old ? "old interface" : "";
    list.append(h("a", { class: "rcard", href: "#/item/" + it.id },
      h("div", {}, h("b", {}, it.title), " ", h("span", { class: "tag k-" + it.kind }, KIND_LABEL[it.kind]), iface ? h("span", { class: "tag i" }, iface) : null,
        it.conflict ? h("span", { class: "tag warnb" }, "conflict recorded") : null, it.n_issues ? h("span", { class: "tag warnb" }, `${it.n_issues} open item${it.n_issues > 1 ? "s" : ""} (may be related)`) : null,
        it.thin ? h("span", { class: "tag" }, "few sources") : null),
      h("div", { class: "muted" }, it.description || it.snippet),
      aka.length ? h("div", { class: "muted" }, "also known as: " + aka.join(", ")) : null));
  }
  if (res.length > 100) list.append(h("p", { class: "muted" }, "Showing the first 100. Narrow the search with the filters."));
  if (!res.length) list.append(h("p", {}, "Nothing found. Try another spelling (hyphen, space or joined words all work), clear a filter, or ", h("a", { href: "#/" }, "start from a topic"), "."));
  v.append(h("div", { class: "content wide" }, top, h("div", { class: "resgrid" }, facets, list)));
}

/* ---- item page ---- */
function uInline(text, item) {
  const X = userInit(); let s = esc(text);
  s = s.replace(/\*\*([^*]+)\*\*/g, "<b>$1</b>").replace(/`([^`]+)`/g, "<code>$1</code>");
  s = s.replace(/\[src: ([^\]]+)\]/g, (_, list) => list.split(/[,;]\s*/).map(p => `<a class="src" href="${blob(p.trim())}" target="_blank" rel="noopener" title="${p.trim()}">src</a>`).join(" "));
  s = s.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (_, t, u) => {
    if (/^https?:/.test(u)) return `<a href="${u}" target="_blank" rel="noopener">${t}</a>`;
    const path = u.split("#")[0]; const dir = item.path.split("/").slice(0, -1);
    const resolved = []; for (const seg of [...dir, ...path.split("/")]) { if (seg === "..") resolved.pop(); else if (seg !== ".") resolved.push(seg); }
    const id = X.byPath[resolved.join("/")];
    return id && !path.endsWith("faq.md") ? `<a href="#/item/${id}">${t}</a>` : `<a href="${blob(resolved.join("/"))}" target="_blank" rel="noopener">${t}</a>`;
  });
  return s;
}
function renderBody(item, body) {
  const root = h("div", { class: "md hide-old" }); const stack = [{ ul: null, indent: -1, li: null }]; let hideLevel = 0, oldCount = 0;
  const tag = (el, text) => { if (/old interface/i.test(text) && !/new interface/i.test(text)) { el.classList.add("old"); oldCount++; } };
  const lines = body.split("\n"); let i = 0;
  const closeAll = () => { stack.length = 1; stack[0].ul = null; };
  const add = el => { root.append(el); return el; };
  while (i < lines.length) {
    const raw = lines[i], hd = raw.match(/^(#{1,4}) (.*)$/), m = raw.match(/^(\s*)- (.*)$/);
    if (hd) { closeAll(); const lvl = hd[1].length; if (lvl === 1) { i++; continue; }
      if (hideLevel && lvl <= hideLevel) hideLevel = 0;
      const el = h("h" + Math.min(lvl, 4)); el.innerHTML = uInline(hd[2], item);
      if (/old interface/i.test(hd[2]) && !/new interface/i.test(hd[2])) { hideLevel = lvl; }
      if (hideLevel) { el.classList.add("old"); oldCount++; } add(el); i++; continue; }
    if (raw.startsWith("|")) { closeAll(); const rows = []; while (i < lines.length && lines[i].startsWith("|")) { rows.push(lines[i]); i++; }
      const cells = r => r.trim().replace(/^\||\|$/g, "").split("|").map(c => c.trim()); const tb = h("table"); const dataRows = rows.filter((r, k) => k !== 1);
      dataRows.forEach((r, k) => { const tr = h("tr"); cells(r).forEach(c => { const td = h(k === 0 ? "th" : "td"); td.innerHTML = uInline(c, item); tr.append(td); }); tb.append(tr); });
      if (hideLevel) tb.classList.add("old"); add(tb); continue; }
    if (m) { const ind = m[1].length;
      while (stack.length > 1 && stack[stack.length - 1].indent > ind) stack.pop();
      let top = stack[stack.length - 1];
      if (!top.ul || top.indent < ind) { const ul = h("ul"); (top.li || root).append(ul); top = { ul, indent: ind, li: null }; stack.push(top); }
      const li = h("li"); li.innerHTML = uInline(m[2], item); top.ul.append(li); top.li = li;
      if (hideLevel) li.classList.add("old"); else tag(li, m[2]); i++; continue; }
    if (!raw.trim()) { closeAll(); i++; continue; }
    closeAll(); const p = h("p"); p.innerHTML = uInline(raw.trim(), item); if (hideLevel) p.classList.add("old"); else tag(p, raw); add(p); i++;
  }
  return { root, oldCount };
}
async function viewItem(v, id, hash) {
  const X = userInit(), it = X.byId[id];
  if (!it) { v.append(h("div", { class: "content" }, h("p", {}, "Page not found. "), h("a", { href: "#/" }, "Back to search"))); return; }
  if (!BODIES.p) { try { BODIES.p = await (await fetch("data/bodies.json")).json(); } catch (e) { BODIES.p = {}; } }
  if (location.hash.indexOf("#/item/") !== 0) return;
  const node = X.N[it.concept], back = h("a", { href: "#", onclick: e => { e.preventDefault(); history.length > 1 ? history.back() : (location.hash = "#/"); } }, "← back");
  const link = i => h("a", { class: "chip", href: "#/item/" + i.id }, i.title);
  const conceptChip = cid => X.byConcept[cid] ? link(X.byConcept[cid]) : null;
  const { root, oldCount } = renderBody(it, BODIES.p[it.id] || "");
  const oldBox = oldCount ? h("label", { class: "oldtoggle" }, h("input", { type: "checkbox", onchange: e => root.classList.toggle("hide-old", !e.target.checked) }), ` Show ${oldCount} old-interface statement${oldCount > 1 ? "s" : ""} (hidden by default)`) : null;
  const faqs = X.items.filter(f => f.kind === "faq" && f.out.includes(it.id));
  const rel = [];
  if (node) {
    const par = node.parents.map(conceptChip).filter(Boolean), kids = node.children.map(conceptChip).filter(Boolean);
    if (par.length) rel.push(h("div", { class: "h3" }, "Part of"), h("div", {}, ...par));
    if (kids.length) rel.push(h("div", { class: "h3" }, "Includes"), h("div", {}, ...kids));
  }
  const outs = it.out.map(o => X.byId[o]).filter(Boolean), ins = it.in.map(o => X.byId[o]).filter(i => i && i.kind !== "faq");
  if (outs.length) rel.push(h("div", { class: "h3" }, "This page links to"), h("div", {}, ...outs.map(link)));
  if (ins.length) rel.push(h("div", { class: "h3" }, `Linked from (${ins.length})`), h("div", {}, ...ins.slice(0, 30).map(link)));
  if (faqs.length) rel.push(h("div", { class: "h3" }, "Related questions"), h("div", {}, ...faqs.map(link)));
  const srcGroups = {}; it.sources.forEach(s => (srcGroups[s.split("/")[1]] = srcGroups[s.split("/")[1]] || []).push(s));
  const caveats = [];
  if (it.conflict) caveats.push(h("p", {}, h("b", {}, "Conflict recorded: "), "sources disagree on this page. See the Conflicts section below."));
  if (it.thin) caveats.push(h("p", {}, h("b", {}, "Thinly sourced: "), "this page rests on few source files."));
  if (it.issues.length) caveats.push(h("details", {}, h("summary", {}, h("b", {}, `${it.issues.length} open item${it.issues.length > 1 ? "s" : ""} that may be related`), " (matched by name, not verified)"),
    h("ul", {}, ...it.issues.map(x => { const li = h("li"); li.innerHTML = uInline(x, { path: "wiki/known-issues.md" }); return li; }))));
  v.append(h("div", { class: "content item" }, back,
    h("div", { class: "itemgrid" },
      h("article", {}, h("h2", {}, it.title), h("div", {}, h("span", { class: "tag k-" + it.kind }, KIND_LABEL[it.kind]),
        it.n_new ? h("span", { class: "tag i" }, "mentions new interface") : null, it.n_old ? h("span", { class: "tag i" }, "mentions old interface") : null),
        it.description ? h("p", { class: "lead" }, it.description) : null,
        it.labels.length > 1 ? h("div", {}, h("span", { class: "muted" }, "Also known as: "), ...it.labels.slice(1).map(l => h("span", { class: "chip" }, l))) : null,
        caveats.length ? h("div", { class: "caveat" }, ...caveats) : null, oldBox, root,
        h("p", { class: "muted" }, h("a", { href: blob(it.path), target: "_blank", rel: "noopener" }, "View this page on GitHub"))),
      h("aside", { class: "relpanel" }, h("div", { class: "h3", style: "margin-top:0" }, "Related"), ...rel,
        h("div", { class: "h3" }, "Sources (" + it.sources.length + ")"),
        ...Object.entries(srcGroups).map(([k, arr]) => h("details", {}, h("summary", {}, `${SRC_LABEL[k] || k} (${arr.length})`), ...arr.slice(0, 60).map(p => h("div", {}, h("a", { href: blob(p), target: "_blank", rel: "noopener" }, p.split("/").slice(2).join("/") || p))))))
    )));
}

/* ---------- boot ---------- */
document.addEventListener("click", e => { const d = $("#docs"); if (d && d.open && !d.contains(e.target)) d.open = false; });
async function boot() {
  try {
    for (const k of ["meta", "taxonomy", "vocabulary", "sources", "findings", "glossary", "wiki", "user"]) {
      const r = await fetch(`data/${k}.json`); if (!r.ok) throw new Error(`${k}.json: ${r.status}`); D[k] = await r.json();
    }
  } catch (e) { $("#view").replaceChildren(h("p", { class: "pad warn" }, "Could not load data: " + e.message + ". Run scripts/build_site_data.py and serve site/ over HTTP.")); return; }
  $("#guide").href = blob("docs/maintaining.md");
  $("#wfm").href = blob("docs/workflow-maintainers.md");
  $("#wfa").href = blob("docs/workflow-sketch.md");
  document.body.dataset.mode = "user";
  addEventListener("hashchange", route); route();
}
boot();
