"use strict";
const D = {}; // loaded data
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
  const [, sec = "vocabulary", sub = "", arg = ""] = (location.hash || "#/vocabulary").split("/");
  for (const a of document.querySelectorAll("#nav a")) a.classList.toggle("on", a.dataset.s === sec);
  const subnav = $("#subnav"), tabs = SUBTABS[sec]; subnav.hidden = !tabs;
  if (tabs) { subnav.replaceChildren(...tabs.map(([k, label]) => h("a", { href: `#/${sec}/${k}`, class: k === (sub || tabs[0][0]) ? "on" : "" }, label))); }
  const v = $("#view"); v.replaceChildren();
  if (sec === "vocabulary") viewVocabulary(v);
  else if (sec === "sources") viewSources(v, sub);
  else if (sec === "wiki") viewWiki(v, sub || "overview");
  else if (sec === "taxonomy") {
    if (sub === "findings") viewFindings(v);
    else if (sub === "glossary") viewGlossary(v);
    else viewTree(v, decodeURIComponent(arg));
  } else v.append(h("p", { class: "pad" }, "Unknown view."));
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
  const RH = 30, CW = 250, PAD = 24;
  const q = h("input", { placeholder: "Search label, altLabel, definition…", style: "width:240px" });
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
      const t = el("text", { x: 11, y: 5 }, g); t.textContent = n.label; t.addEventListener("click", () => select(id));
      if (collapsed.has(id)) { const k = el("text", { x: 11 + n.label.length * 8.4 + 6, y: 5, class: "cnt" }, g); k.textContent = "+" + count(id); }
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
      n ? h("a", { class: "chip", href: `#/taxonomy/tree/${encodeURIComponent(n.id)}` }, "show in tree") : null,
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
  const charts = h("div", { class: "cols" }); const tableCard = h("div", { class: "card" }); const detail = h("div", { class: "card" }, h("p", { class: "muted" }, "Select a source."));
  c.append(charts, h("div", { class: "two" }, tableCard, detail)); v.append(c);
  const q = h("input", { placeholder: "Search sources…", style: "width:240px" }); q.addEventListener("input", renderTable);
  const visible = () => { const s = q.value.trim().toLowerCase(); return S.filter(x => (!filt.type || x.type === filt.type) && (!filt.schedule || x.schedule === filt.schedule) && (!filt.authority || x.authority === filt.authority) && (!filt.ingested || x.ingested === filt.ingested) && (!s || (x.title + x.description + x.id + x.url).toLowerCase().includes(s))); };
  function chart(title, key) {
    const cnt = {}; S.forEach(x => cnt[x[key]] = (cnt[x[key]] || 0) + 1);
    const max = Math.max(...Object.values(cnt)); const g = h("div", { class: "hbars" });
    for (const [k, n] of Object.entries(cnt).sort((a, b) => b[1] - a[1])) {
      g.append(h("span", { class: "l" + (filt[key] === k ? " on" : ""), onclick: () => { filt[key] = filt[key] === k ? null : k; renderCharts(); renderTable(); } }, k || "(none)"),
        h("span", { class: "b" }, h("i", { style: `width:${100 * n / max}%` })), h("span", {}, n));
    }
    return h("div", { class: "card" }, h("h3", { style: "margin-top:0" }, title), g);
  }
  function renderCharts() { charts.replaceChildren(chart("By type", "type"), chart("By update schedule", "schedule"), chart("By ingestion", "ingested"), chart("By authority", "authority")); }
  function renderTable() {
    const rows = visible(); const t = h("table", {}, h("tr", {}, ...["Source", "Type", "Schedule", "Last ingested", "Modified"].map(x => h("th", {}, x))));
    for (const x of rows) t.append(h("tr", { class: "row" + (open === x.id ? " on" : ""), onclick: () => { open = x.id; renderDetail(x); renderTable(); } },
      h("td", {}, x.title, h("div", { class: "muted" }, x.id)), h("td", {}, x.type), h("td", {}, x.schedule), h("td", {}, x.last_ingested || h("span", { class: "warn" }, "never")), h("td", {}, x.modified)));
    tableCard.replaceChildren(h("div", { class: "bar", style: "padding:0 0 10px;border:0" }, q, h("span", { class: "muted" }, `${rows.length} of ${S.length}`)), t);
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
const AI_NOTICE = () => h("div", { class: "notice" }, h("b", {}, "AI-generated and AI-changed content. "),
  "The wiki pages are written and updated by AI agents only. Pages are never marked verified by an agent, and ", h("b", {}, `${D.wiki.pages.filter(p => p.verified).length} of ${D.wiki.pages.length}`),
  " pages carry a human verification. Treat everything here as a map into the cited raw sources, not as reviewed fact.");
function viewWiki(v, sub) {
  const W = D.wiki, c = h("div", { class: "content" }, AI_NOTICE());
  if (sub === "known-issues") { c.append(h("div", { class: "card" }, h("p", { class: "muted" }, "Rendered from wiki/known-issues.md (", h("a", { href: blob("wiki/known-issues.md"), target: "_blank", rel: "noopener" }, "source"), ")."), miniMd(W.known_issues))); v.append(c); return; }
  if (sub === "log") { c.append(h("div", { class: "card" }, h("p", { class: "muted" }, "Rendered from wiki/log.md, newest first (", h("a", { href: blob("wiki/log.md"), target: "_blank", rel: "noopener" }, "source"), ")."), miniMd(W.log))); v.append(c); return; }
  const count = (arr, f) => { const m = {}; arr.forEach(x => { const k = f(x) || "(none)"; m[k] = (m[k] || 0) + 1; }); return Object.entries(m).sort((a, b) => b[1] - a[1]); };
  const bars = (title, entries, note) => { const max = Math.max(...entries.map(e => e[1]), 1), g = h("div", { class: "hbars" });
    entries.forEach(([k, n]) => g.append(h("span", {}, k), h("span", { class: "b" }, h("i", { style: `width:${100 * n / max}%` })), h("span", {}, n)));
    return h("div", { class: "card" }, h("h3", { style: "margin-top:0" }, title), g, note ? h("p", { class: "muted" }, note) : null); };
  const nIssues = (W.known_issues.match(/^- /gm) || []).length, nLog = (W.log.match(/^## /gm) || []).length;
  const cited = W.raw.filter(r => r.cited).length;
  c.append(h("div", { class: "card" }, h("h2", {}, "Wiki overview"), h("p", { class: "muted" }, `Built ${W.generated} from wiki/ and raw/.`),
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

/* ---------- boot ---------- */
async function boot() {
  try {
    for (const k of ["meta", "taxonomy", "vocabulary", "sources", "findings", "glossary", "wiki"]) {
      const r = await fetch(`data/${k}.json`); if (!r.ok) throw new Error(`${k}.json: ${r.status}`); D[k] = await r.json();
    }
  } catch (e) { $("#view").replaceChildren(h("p", { class: "pad warn" }, "Could not load data: " + e.message + ". Run scripts/build_site_data.py and serve site/ over HTTP.")); return; }
  $("#guide").href = blob("docs/maintaining.md");
  $("#wfm").href = blob("docs/workflow-maintainers.md");
  $("#wfa").href = blob("docs/workflow-sketch.md");
  $("#built").textContent = `${Object.keys(D.taxonomy.nodes).length} concepts · ${D.sources.sources.length} sources`;
  addEventListener("hashchange", route); route();
}
boot();
