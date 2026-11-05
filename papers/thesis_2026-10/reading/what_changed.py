"""What changed between two YZU Word builds, chapter by chapter, as HTML (old words struck through in red, new words in green).
Usage: python3 what_changed.py OLD.docx NEW.docx OUT.html"""
import sys, re, html, difflib, collections, docx
OLD, NEW, OUT = sys.argv[1:4]
SKIP_STYLES = ("TOC", "toc", "table of figures", "Table of Figures")

def load(p):
    from docx.table import Table
    from docx.text.paragraph import Paragraph
    d = docx.Document(p); out = []; sec = "Front matter"; tabs = []; caps = []; lastcap = ""; parent = ""
    FLOAT = ("Table Caption", "Table Note", "Figure Caption", "Image Caption", "Captioned Figure")
    for el in d.element.body.iterchildren():
        tag = el.tag.split("}")[1]
        if tag == "p":
            q = Paragraph(el, d); t = re.sub(r"\s+", " ", q.text).strip(); st = q.style.name if q.style is not None else ""
            if not t or st.startswith(SKIP_STYLES) or st == "Insert Marker": continue
            if st in ("Heading 1", "Front Heading"): sec = t
            if re.match(r"^\*?Table [A-E]?\d+[.:]", t) and len(t) < 200: lastcap = t; parent = t
            elif re.match(r"^\*?Table [A-E]?\d+ \(continued\)", t) and len(t) < 200: lastcap = parent + " || " + re.sub(r"^\*?Table [A-E]?\d+ \(continued\)\.\s*", "", t)
            elif re.match(r"^\*?Panel [A-Z]\.", t) and len(t) < 200 and parent: lastcap = parent + " || " + t.strip("*")
            s2 = sec
            if st in FLOAT or (re.match(r"^(Table|Figure) [A-E]?\d+", t) and sec == "References"):
                s2 = "Table and figure captions and notes" if not re.match(r"^(Appendix|Table [A-E]\d)", t) else sec
            if sec == "References" and st in ("Table Note",): s2 = "Table and figure captions and notes"
            out.append((s2, st, t))
        elif tag == "tbl":
            tb = Table(el, d); grid = []
            for r in tb.rows:
                row = []; prev = None
                for c in r.cells:
                    if c._tc is prev: continue
                    prev = c._tc; row.append(re.sub(r"\s+", " ", c.text).strip())
                grid.append(row)
            if lastcap: caps.append(lastcap); tabs.append(grid)
    return out, tabs, caps

def esc(s): return html.escape(s)
def inline(a, b):
    A, B = a.split(" "), b.split(" "); sm = difflib.SequenceMatcher(None, A, B, autojunk=False); o = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal": o.append(esc(" ".join(A[i1:i2])))
        else:
            if i2 > i1: o.append(f"<del>{esc(' '.join(A[i1:i2]))}</del>")
            if j2 > j1: o.append(f"<ins>{esc(' '.join(B[j1:j2]))}</ins>")
    return " ".join(o)
def ratio(a, b): return difflib.SequenceMatcher(None, a.split(), b.split(), autojunk=False).ratio()

A, TA, CA = load(OLD); B, TB, CB = load(NEW)
order = []
for s, _, _ in B:
    if s not in order: order.append(s)
blocks = collections.defaultdict(list); stats = collections.defaultdict(lambda: [0, 0, 0])
sm = difflib.SequenceMatcher(None, [t for _, _, t in A], [t for _, _, t in B], autojunk=False)
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == "equal": continue
    olds, news = A[i1:i2], B[j1:j2]; used = set(); items = []
    for n in news:
        best, bi = 0, None
        for k, o in enumerate(olds):
            if k in used: continue
            r = ratio(o[2], n[2])
            if r > best: best, bi = r, k
        if bi is not None and best >= 0.45: used.add(bi); items.append(("chg", olds[bi][2], n[2], n[0], best))
        else: items.append(("new", "", n[2], n[0], 0))
    for k, o in enumerate(olds):
        if k not in used: items.append(("gone", o[2], "", (B[j1][0] if j1 < len(B) else o[0]), 0))
    for it in items:
        sec = it[3]; blocks[sec].append(it); stats[sec][{"chg": 0, "new": 1, "gone": 2}[it[0]]] += 1

def title(s): return s
H = ["<!DOCTYPE html><html><head><meta charset='utf-8'><title>What changed, 30 Oct to 5 Nov</title><style>",
     "body{font-family:'Source Serif 4',Georgia,serif;font-size:10.5pt;line-height:1.45;max-width:170mm;margin:auto}",
     "h1{font-size:16pt}h2{font-size:13pt;border-bottom:1px solid #999;margin-top:22px;page-break-after:avoid}",
     "del{color:#b00000;text-decoration:line-through;background:#fde8e8}ins{color:#006400;text-decoration:none;background:#e3f6e3}",
     ".p{margin:8px 0 10px 0;padding:4px 8px;border-left:3px solid #ccc}.new{border-left-color:#2a8a2a}.gone{border-left-color:#c03030}",
     ".tag{font-family:sans-serif;font-size:8pt;color:#555;text-transform:uppercase;letter-spacing:.04em}",
     "table.s{border-collapse:collapse;font-size:9.5pt}table.s td,table.s th{border:1px solid #bbb;padding:2px 6px;text-align:left}",
     ".lab{font-family:sans-serif;font-size:8.5pt;color:#333}</style></head><body>",
     "<h1>What changed between the file sent on 30 October and the 5 November version</h1>",
     "<p>Each changed paragraph appears once. <del>Struck-through red words</del> were taken out; <ins>green words</ins> are new. ",
     "A paragraph rewritten from scratch is shown as the old version and then the new one. Unchanged paragraphs are not shown. ",
     "The tables are compared at the end: their columns, the rows added or removed, and how many of their numbers are unchanged. The contents and the lists of tables and figures are left out, because Word updates them itself.</p>",
     "<h2>Summary</h2><table class='s'><tr><th>Part</th><th>Paragraphs changed</th><th>New</th><th>Removed</th></tr>"]
for s in order:
    if s in stats: c = stats[s]; H.append(f"<tr><td>{esc(s)}</td><td>{c[0]}</td><td>{c[1]}</td><td>{c[2]}</td></tr>")
H.append("</table>")
for s in order:
    if s not in blocks: continue
    H.append(f"<h2>{esc(s)}</h2>")
    for kind, o, n, _, r in blocks[s]:
        if kind == "chg" and r >= 0.6: H.append(f"<div class='p'><span class='tag'>changed</span><br>{inline(o, n)}</div>")
        elif kind == "chg": H.append(f"<div class='p'><span class='tag'>rewritten: old</span><br><del>{esc(o)}</del><br><span class='tag'>new</span><br><ins>{esc(n)}</ins></div>")
        elif kind == "new": H.append(f"<div class='p new'><span class='tag'>new paragraph</span><br><ins>{esc(n)}</ins></div>")
        else: H.append(f"<div class='p gone'><span class='tag'>removed paragraph</span><br><del>{esc(o)}</del></div>")
# tables: match by caption title (and panel) without numbers; report structure and how many numbers carry over
def key(c):
    parts = c.split(" || ")
    k = re.sub(r"^Table [A-E]?\d+\.\s*", "", parts[0]).split(" (")[0].strip().lower()
    k = re.sub(r"\s*(?:of|in) table \d+", "", k)
    return k + (" || " + parts[1].lower() if len(parts) > 1 else "")
def tabno(c): m = re.match(r"^(Table [A-E]?\d+)", c); return m.group(1) if m else c[:20]
def label(c):
    parts = c.split(" || "); return tabno(parts[0]) + ". " + key(parts[0]).capitalize() + (", " + parts[1] if len(parts) > 1 else "")
NUM = re.compile(r"^[−\-]?\d[\d,]*\.?\d*")
def nums(g): return collections.Counter(NUM.match(x).group(0) for r in g for x in r[1:] if NUM.match(x))
def header(g):
    hs = [r for r in g[:3] if r and (r[0] in ("", "Variables", "Sample", "Comparison", "Period", "Assumption", "Platform") or r[0].startswith(("Dependent", "Sample")))]
    return " / ".join(" | ".join(x for x in r[1:] if x) for r in hs[:2])
H.append("<h2>Tables</h2><p class='lab'>Each table is matched with its earlier self by title, so a renumbered or moved table is compared correctly. "
         "For each table: its columns before and now, the rows added or removed, and how many of its numbers also appear in the 30 October version. "
         "Numbers change where controls or samples changed; Chapter 5 above says why. Captions are compared in the section above.</p>")
old_by = {key(c): (c, g) for c, g in zip(CA, TA)}
for c, g in zip(CB, TB):
    k = key(c); oc = old_by.pop(k, None)
    if oc is None:
        H.append(f"<div class='p new'><span class='tag'>new table</span><br><b>{esc(label(c))}</b></div>"); continue
    og = oc[1]
    olab = [r[0] for r in og if r and r[0]]; nlab = [r[0] for r in g if r and r[0]]
    hdr = set(x for x in olab + nlab if x in ("Variables", "Sample", "Comparison", "Period", "Assumption", "Platform") or x.startswith(("Dependent", "*Sample", "*Dependent")))
    addr = [x for x in nlab if x not in olab and x not in hdr]; remr = [x for x in olab if x not in nlab and x not in hdr]
    no, nn = nums(og), nums(g); same = sum((no & nn).values()); tot = sum(nn.values())
    ho, hn = header(og), header(g)
    moved = tabno(oc[0].split(" || ")[0]) != tabno(c.split(" || ")[0])
    if not (addr or remr or ho != hn or same != tot or moved): continue
    H.append(f"<div class='p'><b>{esc(label(c))}</b>" + (f" <span class='lab'>(was {esc(tabno(oc[0]))})</span>" if moved else "") + "<br>")
    if ho != hn: H.append(f"<span class='lab'>Columns before:</span> {esc(ho) or '(none)'}<br><span class='lab'>Columns now:</span> {esc(hn) or '(none)'}<br>")
    if addr: H.append(f"<span class='lab'>Rows added:</span> <ins>{esc('; '.join(addr))}</ins><br>")
    if remr: H.append(f"<span class='lab'>Rows removed:</span> <del>{esc('; '.join(remr))}</del><br>")
    H.append(f"<span class='lab'>Numbers: {same} of {tot} also appear in the 30 October version of this table.</span>")
    H.append("</div>")
for k, (c, g) in old_by.items():
    H.append(f"<div class='p gone'><span class='tag'>no longer a table here (moved or removed)</span><br><b>{esc(label(c))}</b></div>")
H.append("</body></html>")
open(OUT, "w", encoding="utf8").write("\n".join(H))
print({s: stats[s] for s in order if s in stats}); print("tables before/after", len(TA), len(TB), "captions", len(CA), len(CB))
