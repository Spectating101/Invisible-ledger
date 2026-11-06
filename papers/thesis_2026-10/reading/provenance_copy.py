"""Reading copy of the current thesis with every paragraph labelled by where its wording comes from (6 Nov 2026).
Labels: HER WORDING (contains text Prof. Kong typed in her 28 Oct tracked changes), UNCHANGED since the file sent on 30 Oct,
CHANGED since 30 Oct (with the changes marked), NEW since 30 Oct. Main text, front matter, captions and notes; tables and the contents are left out.
Usage: python3 provenance_copy.py HER_28OCT.docx SENT_30OCT.docx CURRENT.docx OUT.html"""
import sys, re, html, difflib, zipfile, docx
HER, SENT, CUR, OUT = sys.argv[1:5]
SKIP = ("TOC", "toc", "table of figures", "Table of Figures", "Insert Marker")
norm = lambda s: re.sub(r"\s+", " ", s).strip()
def paras(p):
    out, sec = [], "Front matter"
    for q in docx.Document(p).paragraphs:
        t, st = norm(q.text), (q.style.name if q.style is not None else "")
        if not t or st.startswith(SKIP): continue
        if st in ("Heading 1", "Front Heading"): sec = t
        out.append((sec, st, t))
    return out
# her insertions: whole inserted runs of 30+ characters from her tracked changes of 28 Oct
x = zipfile.ZipFile(HER).read("word/document.xml").decode("utf8")
ins = set()
for p in re.findall(r"<w:p[ >].*?</w:p>", x, re.S):
    for m in re.findall(r"<w:ins [^>]*>(.*?)</w:ins>", p, re.S):
        s = norm("".join(re.findall(r"<w:t(?: [^>]*)?>([^<]*)</w:t>", m)))
        if len(s) >= 30: ins.add(s)
sent = paras(SENT); sent_set = {t for _, _, t in sent}; sent_txt = [t for _, _, t in sent]
cur = paras(CUR)
esc = html.escape
def inline(a, b):
    A, B = a.split(" "), b.split(" "); o = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if op == "equal": o.append(esc(" ".join(A[i1:i2])))
        else:
            if i2 > i1: o.append(f"<del>{esc(' '.join(A[i1:i2]))}</del>")
            if j2 > j1: o.append(f"<ins>{esc(' '.join(B[j1:j2]))}</ins>")
    return " ".join(o)
def her_parts(t): return [s for s in ins if s in t]
H = ["<!DOCTYPE html><html><head><meta charset='utf-8'><title>Provenance reading copy</title><style>",
     "body{font-family:Georgia,serif;font-size:10.5pt;line-height:1.45;max-width:172mm;margin:auto}@page{size:A4;margin:16mm}",
     "h1{font-size:15pt}.sec{font-size:13pt;font-weight:bold;margin-top:18px;border-bottom:1px solid #999}",
     ".p{margin:6px 0 8px 0;padding:3px 8px;border-left:5px solid #ccc}.U{border-left-color:#bbb;color:#333}.C{border-left-color:#d08a00}.N{border-left-color:#2a8a2a}",
     ".tag{font-family:sans-serif;font-size:7.5pt;color:#555;text-transform:uppercase;letter-spacing:.04em}",
     ".her{background:#e6eefc;border-bottom:1px dotted #2a5bd7}del{color:#b00000;background:#fde8e8}ins{color:#006400;background:#e3f6e3;text-decoration:none}",
     "</style></head><body><h1>The thesis as of today, each paragraph labelled by where its wording comes from</h1>",
     "<p class='tag' style='text-transform:none;font-size:9pt'>Left bar: <b>grey</b> = unchanged since the file sent to Prof. Kong on 30 Oct (she has read it in this form); "
     "<b style='color:#d08a00'>orange</b> = changed since 30 Oct (<del>removed</del> / <ins>added</ins>); <b style='color:#2a8a2a'>green</b> = new since 30 Oct. "
     "<span class='her'>Blue-underlined text</span> is wording Prof. Kong typed herself in her 28 Oct tracked changes. Tables and the contents are not shown.</p>"]
counts = {"U": 0, "C": 0, "N": 0, "her": 0}; last = None
for sec, st, t in cur:
    if sec != last: H.append(f"<div class='sec'>{esc(sec)}</div>"); last = sec
    hp = her_parts(t)
    if hp: counts["her"] += 1
    def mark(s):
        s2 = esc(s)
        for h in sorted(hp, key=len, reverse=True): s2 = s2.replace(esc(h), f"<span class='her'>{esc(h)}</span>")
        return s2
    if t in sent_set:
        counts["U"] += 1; H.append(f"<div class='p U'><span class='tag'>unchanged since 30 Oct{' · contains her wording' if hp else ''}</span><br>{mark(t)}</div>")
    else:
        best = difflib.get_close_matches(t, sent_txt, n=1, cutoff=0.45)
        if best:
            counts["C"] += 1; H.append(f"<div class='p C'><span class='tag'>changed since 30 Oct{' · contains her wording' if hp else ''}</span><br>{inline(best[0], t)}</div>")
        else:
            counts["N"] += 1; H.append(f"<div class='p N'><span class='tag'>new since 30 Oct{' · contains her wording' if hp else ''}</span><br>{mark(t)}</div>")
H.insert(8, f"<p class='tag' style='text-transform:none;font-size:9pt'>Paragraphs: {counts['U']} unchanged, {counts['C']} changed, {counts['N']} new; {counts['her']} contain wording she typed herself.</p>")
H.append("</body></html>")
open(OUT, "w", encoding="utf8").write("\n".join(H)); print(counts)
