"""Finishes the YZU-layout Word copy. Usage: python3 yzu_post.py in.docx out.docx [pages.json]
Tables: three rules, 9 pt, widths from content within the 15 cm text width, header repeated, rows kept whole. Captions: label bold. Figures: at most 15 cm wide.
Page numbers: the front matter (title page to the list of figures) is numbered i, ii, iii (the title page counted but not printed), the main text from Chapter 1
is numbered 1, 2, 3 (two sections). Contents, list of tables and list of figures are real Word fields (TOC), written with the page numbers found in a first
pass (pages.json), so they are right as delivered and refresh in Word with Ctrl+A, F9."""
import sys, os, re, json, copy, docx
from docx.shared import Pt, Mm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
src, out = sys.argv[1], sys.argv[2]
PAGES = json.load(open(sys.argv[3])) if len(sys.argv) > 3 and os.path.exists(sys.argv[3]) else {}
d = docx.Document(src)
TW_L = 16838 - 2268 - 1134                                            # 2 Nov 2026: text width of a landscape A4 page with the same margins (13436 twips)
TW = 8505                                                           # 15 cm in twips
def rule(edge, sz):
    el = OxmlElement(f"w:{edge}"); el.set(qn("w:val"), "single"); el.set(qn("w:sz"), str(sz)); el.set(qn("w:space"), "0"); el.set(qn("w:color"), "000000"); return el
def run_fmt(p, size=None, bold=None):
    for r in p.runs:
        if size: r.font.size = Pt(size)
        if bold is not None: r.font.bold = bold
# equations: markers -> tabs
for p in d.paragraphs:
    if p.style.name.lower() == "equation":
        for r in p.runs:
            if "§T§" in r.text: r.text = r.text.replace("§T§", "\t")
# long equations (5 Nov): each breaks at a chosen term and keeps its number at the right margin (no centring tab, a line break, two tabs before the
# number). Before 5 Nov only equations over 95 characters were broken, at a fixed mark, so (8) also wrapped by itself mid-term and the numbers of (9)
# and (11) dropped below or crowded the expression. Equation (10) is handled below.
# 9 Nov: after a break, the number needs two tabs only if the second line ends before the centre stop (4252 twips, 212.6 pt); a second line that runs past it
# sends the first tab to the right stop and the second beyond the margin (equations (6), (8) and (9) of the 8 Nov file). The second line is measured in the body font.
def _line2_pt(txt):
    try:
        from PIL import ImageFont
        import glob as _g
        fp = next((f for f in [os.path.expanduser("~/.fonts/Times.TTF"), os.path.expanduser("~/.local/share/fonts/Times.TTF"), "/home/phyrexian/.fonts/Times.TTF", "/home/phyrexian/.fonts/times.ttf"] + _g.glob("/usr/share/fonts/**/[Tt]imes*.[tT][tT][fF]", recursive=True) if os.path.exists(f)), None)
        if fp: return ImageFont.truetype(fp, 12).getlength(txt)
    except Exception: pass
    return 6.0 * len(txt)
def _number_tabs(p):
    full = p.text                                                    # python-docx gives a w:br as a newline and keeps the text around it
    tail = full.split("\n")[-1].rsplit("(", 1)[0].strip()
    return 1 if _line2_pt(tail) > 212.6 else 2
BREAKS = {"6": "+ β3 (", "7": "+ γ1", "8": "+ β4", "9": "= (1 +", "11": "+ βm"}
for p in d.paragraphs:
    if p.style.name.lower() != "equation": continue
    mnum = re.search(r"\((\d+)\)\s*$", p.text)
    if not mnum or mnum.group(1) not in BREAKS or "lnCount2022" in p.text: continue
    runs = p.runs; full = "".join(r.text for r in runs); k = full.find(BREAKS[mnum.group(1)])
    if k < 0: continue
    pos = 0
    for r in runs:
        if pos <= k < pos + len(r.text):
            off = k - pos; head, tail = r.text[:off].rstrip(), r.text[off:]
            r2 = copy.deepcopy(r._r); r.text = head
            br = OxmlElement("w:r"); br.append(OxmlElement("w:br")); r._r.addnext(br); br.addnext(r2); docx.text.run.Run(r2, p).text = tail
            break
        pos += len(r.text)
    runs = p.runs
    for tb in runs[0]._r.findall(qn("w:tab")): runs[0]._r.remove(tb)
    last = runs[-1]._r; tb = last.find(qn("w:tab"))
    if tb is None:
        tb = next(x for r in reversed(runs) for x in r._r.findall(qn("w:tab")))
    if _number_tabs(p) == 2: tb.addprevious(OxmlElement("w:tab"))
# equation (11) (29 Oct): its long names overflow one line, so break before " + β3 lnCount2022" and keep the number at the right margin, as for (6) and (7)
for p in d.paragraphs:
    if p.style.name.lower() == "equation" and "lnCount2022" in p.text:
        runs = p.runs; txt = [r.text for r in runs]
        k = next(i for i, x in enumerate(txt) if "lnCount2022" in x)
        j = max(i for i in range(k + 1) if "+" in txt[i] and (i < k or txt[i].index("+") < txt[i].index("lnCount2022")))
        r = runs[j]; q = r.text.rindex("+") if j < k else r.text.index("+")
        head, tail = r.text[:q].rstrip(), r.text[q:]                # "+ β3 lnCount2022 ..." starts the second line
        r2 = copy.deepcopy(r._r); r.text = head
        br = OxmlElement("w:r"); br.append(OxmlElement("w:br")); r._r.addnext(br); br.addnext(r2); docx.text.run.Run(r2, p).text = tail
        for tb in runs[0]._r.findall(qn("w:tab")): runs[0]._r.remove(tb)
        last = runs[-1]._r; tb = last.find(qn("w:tab"))
        if _number_tabs(p) == 2: tb.addprevious(OxmlElement("w:tab"))
# tables
for t in d.tables:
    n = len(t.columns); lens = [6] * n
    for row in t.rows:
        for i, c in enumerate(row.cells):
            if i < n:
                words = c.text.split() or [""]
                lens[i] = max(lens[i], min(len(c.text), 70) + 4, int(max(len(w) for w in words) * 1.5) + 4)
    tot = sum(lens); wid = [int(TW * x / tot) for x in lens]
    minw = [max((len(w) for row in t.rows for w in (row.cells[i].text.split() or [""])), default=4) * 95 + 180 for i in range(n)]
    deficit = 0
    for i in range(n):
        if wid[i] < minw[i]: deficit += minw[i] - wid[i]; wid[i] = minw[i]
    if deficit:   # 29 Oct: take the shortfall from every column with room above its minimum, in proportion (one column could be crushed to a letter)
        slack = [max(wid[i] - minw[i], 0) for i in range(n)]; tot_s = sum(slack)
        if tot_s >= deficit: wid = [wid[i] - int(deficit * slack[i] / tot_s) for i in range(n)]
        else: wid = [int(TW * m / sum(minw)) for m in minw]          # nothing fits: scale the minimums to the page
    FS = 9; TWx = TW
    if n >= 12: TWx = TW_L; wid = [2300] + [(TW_L - 2300) // (n - 1)] * (n - 1); FS = 8      # 2 Nov 2026 (her #381, #384): the merged correlation matrix sits alone on a landscape page
    elif n >= 9: TWx = TW_L; wid = [2400] + [(TW_L - 2400) // (n - 1)] * (n - 1); FS = 8      # 2 Dec 2026: Tables 4 and 6 (eight and nine columns of results, K265/K268/K273) on landscape pages, as the correlation matrix
    tblPr = t._tbl.tblPr
    for tag in ("w:tblBorders", "w:tblW", "w:tblLayout", "w:tblCellMar"):
        for old in tblPr.findall(qn(tag)): tblPr.remove(old)
    b = OxmlElement("w:tblBorders"); b.append(rule("top", 8)); b.append(rule("bottom", 8)); tblPr.append(b)
    w = OxmlElement("w:tblW"); w.set(qn("w:w"), str(TWx)); w.set(qn("w:type"), "dxa"); tblPr.append(w)
    lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tblPr.append(lay)
    mar = OxmlElement("w:tblCellMar")
    # Table 4 Panel A: retain its diagnostic rows on the opening page without
    # shrinking the 9 pt type or changing any results. Other tables keep 1.5 pt.
    growth_panel = (n == 5 and len(t.rows) > 2
                    and t.rows[0].cells[0].text.strip() == "Sample"
                    and t.rows[0].cells[1].text.strip() == "All platforms"
                    and t.rows[2].cells[0].text.strip() == "TransValueGrowth")
    vertical_pad = 15 if growth_panel else (0 if 9 <= n < 12 else 30)  # twips: 0.75 pt / 1.5 pt; 2 Dec 2026: no padding in the landscape regression tables (Tables 4 and 6), so each panel fits its page
    for edge, v in (("top", vertical_pad), ("left", 0), ("bottom", vertical_pad), ("right", 40 if n >= 10 else 100)):
        e = OxmlElement(f"w:{edge}"); e.set(qn("w:w"), str(v)); e.set(qn("w:type"), "dxa"); mar.append(e)
    tblPr.append(mar)
    for i, gc in enumerate(t._tbl.tblGrid.findall(qn("w:gridCol"))): gc.set(qn("w:w"), str(wid[i]))
    # 3 Nov 2026 (readability): numbers sit centred under their headers, as in Prof. Kong's sample tables, not flush left; a column counts as numeric when most of its cells are numbers or it holds only short entries (Yes/No, Holds/Fails)
    num_re = re.compile(r"^[<>]?[(\[]?[−-]?\d[\d,.]*[*∗]{0,3}[)\]]?( to [−-]?\d[\d,.]*)?[*∗]{0,3}$")
    centre_cols = set()
    for ci in range(1, n):
        cells = [row.cells[ci].text.strip() for row in t.rows[1:] if ci < len(row.cells)]
        cells = [x for x in cells if x]
        if cells and (sum(bool(num_re.match(x)) for x in cells) >= 0.7 * len(cells) or max(len(x) for x in cells) <= 8): centre_cols.add(ci)
    r0c = t.rows[0].cells                                    # a two-row header: group names over their columns (Panel B of Table 4), the rule goes under the second row
    grp_hdr = len(r0c) > 4 and r0c[0].text.strip() in ("Comparison", "") and bool(r0c[1].text.strip()) and not r0c[2].text.strip()   # 4 Nov 2026: Table 2 now opens with its group row, as in her marked file
    sample_hdr = len(t.rows) > 2 and r0c[0].text.strip() == "Sample" and t.rows[1].cells[0].text.strip() == "Variables"   # her move in Table 4 Panel A: the Sample row above the column numbers
    hdr2 = grp_hdr or sample_hdr
    hdr_last = 1 if hdr2 else 0
    HFS = FS                                              # header type size
    if 4 <= n <= 8 and 0 not in centre_cols and n < 10:
        tight = sum(max((len(w) for w in (t.rows[0].cells[i].text.split() or [""])), default=4) for i in range(1, n))
        lab0 = max((len(row.cells[0].text) for row in t.rows[1:]), default=0)
        if tight >= 45 and lab0 >= 24:                    # 3 Nov 2026 (Table 8): long variable names over numeric columns squeezed the label column to a few letters per line
            HFS = FS - 1
            need = [0] * n
            for i in range(1, n):
                hw = max((len(w) for w in (t.rows[0].cells[i].text.split() or [""])), default=4)
                cl = max((len(row.cells[i].text) * (1.18 if ("*" in row.cells[i].text or "∗" in row.cells[i].text) else 1.0) for row in t.rows[1:]), default=4)   # 4 Nov 2026: asterisks are as wide as digits; a coefficient with three stars (0.986***) wrapped in a 775-twip column
                need[i] = max(hw * 83 + 170, cl * 78 + 150)
            first = TWx - sum(need[1:])
            if first >= 1300:                                 # 4 Nov 2026: Table 8 Panel B (first column 1,409) wrapped its labels over six lines at the default width
                wid = [first] + need[1:]
                for gi, gc in enumerate(t._tbl.tblGrid.findall(qn("w:gridCol"))): gc.set(qn("w:w"), str(wid[gi]))
    for ri, row in enumerate(t.rows):
        trPr = row._tr.get_or_add_trPr(); trPr.append(OxmlElement("w:cantSplit"))
        if ri <= hdr_last: trPr.append(OxmlElement("w:tblHeader"))
        for ci, c in enumerate(row.cells):
            tcPr = c._tc.get_or_add_tcPr()
            for old in tcPr.findall(qn("w:tcW")): tcPr.remove(old)
            tw = OxmlElement("w:tcW"); tw.set(qn("w:w"), str(wid[ci])); tw.set(qn("w:type"), "dxa"); tcPr.insert(0, tw)
            if ri == hdr_last:
                tb = OxmlElement("w:tcBorders"); tb.append(rule("bottom", 5)); tcPr.append(tb)
            elif grp_hdr and ri == 0 and 1 <= ci <= 4:
                tb = OxmlElement("w:tcBorders"); tb.append(rule("bottom", 3)); tcPr.append(tb)
            for p in c.paragraphs:
                pf = p.paragraph_format; pf.alignment = WD_ALIGN_PARAGRAPH.CENTER if ci in centre_cols else WD_ALIGN_PARAGRAPH.LEFT; pf.space_before = Pt(0); pf.space_after = Pt(0)
                pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY; pf.line_spacing = Pt(9.5 if 9 <= n < 12 else 11)   # 2 Dec 2026: 8 pt type in the landscape regression tables on 9.5 pt lines, so each panel fits its page
                run_fmt(p, HFS if ri <= hdr_last else FS, True if ri <= hdr_last else None)
# significance stars: the plain asterisk (the asterisk operator falls back to a wider font and wraps in narrow columns); a negative number in a table takes the true minus sign, as Table 5 does
for t in d.tables:
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                for r in p.runs:
                    if "∗" in r.text: r.text = r.text.replace("∗", "*")
                    if re.match(r"^\(?-\d", r.text): r.text = re.sub(r"^(\(?)-(?=\d)", "\\1−", r.text)
for p in d.paragraphs:
    for r in p.runs:
        if "∗" in r.text: r.text = r.text.replace("∗", "*")
# panel labels (rows whose other cells are empty) span the whole table, as in a journal's variable table
for t in d.tables:
    for row in t.rows:
        cs = row.cells
        if len(cs) > 1 and cs[0].text.strip().startswith("Panel") and all(not c.text.strip() for c in cs[1:]):
            cs[0].merge(cs[-1])
            for pp_ in row.cells[0].paragraphs: pp_.paragraph_format.keep_with_next = True      # a panel label stays with its first row
# group headers over several columns (a header row such as "Variable | Group A | | | | Group B | | | |") span their columns, centred
for t in d.tables:
    r0 = t.rows[0].cells
    if len(r0) > 4 and r0[0].text.strip() in ("Variable", "Comparison", "") and r0[1].text.strip() and not r0[2].text.strip():
        i = 1
        while i < len(r0):
            j = i + 1
            while j < len(r0) and not r0[j].text.strip(): j += 1
            if r0[i].text.strip() and j - i > 1:
                mc = r0[i].merge(r0[j - 1])
                for pp_ in mc.paragraphs: pp_.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            i = j
# keep tables from splitting badly: a table of up to 36 rows stays whole; a longer one keeps its first three rows and its last two together
for t in d.tables:
    rows = t.rows; nr = len(rows)
    long_text = sum(len(c.text) for r in rows for c in r.cells) > 2000   # 30 Oct: tables of wrapped text (A1, B1, D1) run past a page; chaining them pushes the whole table off its caption's page
    lab = t._tbl.getprevious(); lab_txt = "".join(x.text or "" for x in lab.iter(qn("w:t"))) if lab is not None else ""
    cap = lab.getprevious() if lab is not None else None; cap_txt = "".join(x.text or "" for x in cap.iter(qn("w:t"))) if cap is not None else ""
    after_caption = (lab_txt.startswith("Panel A.") and cap_txt.startswith("This table")) or (lab_txt.startswith("This table") and nr > 20)   # 30 Oct: a first panel, or a long table, under its caption starts on the caption's page and may run on (her sample's Table 4)
    keep = set(range(nr - 1)) if (nr <= 36 and not long_text and not after_caption) else set([0, 1, 2, nr - 2])   # 30 Oct: a panel of up to a page stays whole, so title, note and table share a page in Word and in LibreOffice
    for ri in keep:
        for c in rows[ri].cells:
            for p in c.paragraphs: p.paragraph_format.keep_with_next = True
# Appendix continuations: repeat the table number with the column headers.
# Only the first block under each numbered caption needs it; later panels carry
# their own explicit "Table B3/C3 (continued)" label.
appendix_id = None
for el in d._element.body:
    if el.tag == qn("w:p"):
        txt = "".join(x.text or "" for x in el.iter(qn("w:t"))).strip()
        m = re.match(r"Table ([A-G]\d+)\. ", txt)
        if m: appendix_id = m.group(1)
    elif el.tag == qn("w:tbl") and appendix_id:
        t = docx.table.Table(el, d)
        if appendix_id in {"A1", "B1", "B3", "C1", "C2", "D1"}:
            p = t.rows[0].cells[0].paragraphs[0]
            label = OxmlElement("w:r")
            rp = OxmlElement("w:rPr"); rp.append(OxmlElement("w:b")); label.append(rp)
            tx = OxmlElement("w:t"); tx.text = "Table " + appendix_id
            label.append(tx); label.append(OxmlElement("w:br"))
            p._p.insert(1 if p._p.pPr is not None else 0, label)
            run_fmt(p, 9, True)
        appendix_id = None

# "[Insert Table N about here]": centred, on its own line
for p in d.paragraphs:
    if p.style.name == "Insert Marker":
        pf = p.paragraph_format; pf.alignment = WD_ALIGN_PARAGRAPH.CENTER; pf.first_line_indent = Mm(0); pf.space_before = Pt(6); pf.space_after = Pt(6)
        pf.line_spacing_rule = WD_LINE_SPACING.SINGLE; pf.keep_together = True
# figures and tables after the References: each block starts on a new page (yzu_prep.py puts a "§PB§" paragraph before the block)
first_float = None
for p in list(d.paragraphs):
    if p.text.strip() == "§PB§":
        nxt = p._p.getnext()
        if nxt is not None and nxt.tag == qn("w:p"):
            docx.text.paragraph.Paragraph(nxt, d).paragraph_format.page_break_before = True
        if first_float is None: first_float = nxt
        p._p.getparent().remove(p._p)
# references: left-aligned with a hanging indent (justified text spreads the long web addresses into wide gaps)
in_refs = False
for p in d.paragraphs:
    if p._p is first_float: in_refs = False
    if p.style.name == "Heading 1": in_refs = (p.text.strip() == "References")
    elif in_refs and p.text.strip():
        pf = p.paragraph_format
        pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY; pf.left_indent = Mm(12.5); pf.first_line_indent = Mm(-12.5); pf.space_after = Pt(6)   # justified, as Prof. Kong asked for all text (28 Oct #2400)
        # 29 Oct: zero-width break points inside web addresses, so a long address can wrap instead of stretching the line before it
        for t in p._p.iter(qn("w:t")):
            if t.text and "http" in t.text:
                t.text = re.sub(r"https?://\S+", lambda m: re.sub(r"([/._?=&-])", "\\1\u200b", m.group(0)), t.text)
# space after a table
for tbl in d.element.body.findall(qn("w:tbl")):
    nxt = tbl.getnext()
    if nxt is not None and nxt.tag == qn("w:p"):
        pp = docx.text.paragraph.Paragraph(nxt, d)
        if pp.style.name != "Table Note": pp.paragraph_format.space_before = Pt(8)
# captions: label bold
paras = d.paragraphs
for p in paras:
    sty = p.style.name
    if sty in ("Table Caption", "Figure Caption"):
        m = re.match(r"((?:Table|Figure) [A-Z]?\d+\.)(.*)", p.text, flags=re.S)
        if m:
            for r in list(p.runs): r._r.getparent().remove(r._r)
            r1 = p.add_run(m.group(1)); r1.font.bold = True
            r2 = p.add_run(m.group(2)); r2.font.bold = False
            if sty == "Figure Caption": p.paragraph_format.keep_with_next = True      # the description below stays with its figure
# a table's title, its caption paragraph and its panel labels stay with the table they describe
for p in paras:
    if p.style.name == "Table Caption" or (p.style.name == "Table Note" and (p.text.startswith("This table") or p.text.startswith("Panel ") or re.match(r"Table (?:\d+|[A-G]\d+) \(continued\)\. Panel", p.text))):
        p.paragraph_format.keep_with_next = True
# later panels of a table are labelled in her form ("Table 6 (continued). Panel B. ...") and start a new page, so a page never ends on a panel label
# 9 Nov: only a panel with a long table starts a new page; short panels (Table 5's three 8-row panels, Table 4's Panels B and C) follow on the same page, kept whole by the rules above
for p in paras:
    if p.style.name == "Table Note" and re.match(r"Table \d+ \(continued\)\. Panel", p.text):   # main tables only: appendix panels keep their own rules
        nt = p._p.getnext()
        while nt is not None and nt.tag != qn("w:tbl"): nt = nt.getnext()
        if nt is not None and len(nt.findall(qn("w:tr"))) > 16: p.paragraph_format.page_break_before = True   # Table 5 panels have 13 rows; Table 4 Panel A has 26
# 9 Nov: a panel label that follows a table gets space above it, so it does not sit on the table's closing rule
for p in paras:
    if p.style.name == "Table Note" and re.match(r"(?:Table (?:\d+|[A-G]\d+) \(continued\)\. )?Panel [B-Z]\.", p.text):
        prv = p._p.getprevious()
        if prv is not None and prv.tag == qn("w:tbl"): p.paragraph_format.space_before = Pt(14)
# 9 Nov: in a row whose label wraps (an interaction such as IndonesiaRegion × TransValueGrowth), the coefficients sit on the label's last line, next to their standard errors below
for t in d.tables:
    for ri, r in enumerate(t.rows):
        if "×" in r.cells[0].text and ri + 1 < len(t.rows) and not t.rows[ri + 1].cells[0].text.strip():   # only when its standard errors are in the row below (not Table C7)
            for c in r.cells[1:]:
                tcPr = c._tc.get_or_add_tcPr()
                for old in tcPr.findall(qn("w:vAlign")): tcPr.remove(old)
                va = OxmlElement("w:vAlign"); va.set(qn("w:val"), "bottom"); tcPr.append(va)
# figures: at most 15 cm wide and 10 cm tall, centred, kept with the caption
for idx, p in enumerate(paras):
    if p._p.xpath(".//w:drawing"):
        for shp in p._p.xpath(".//wp:inline"):
            ext = shp.find(qn("wp:extent")); cx, cy = int(ext.get("cx")), int(ext.get("cy"))
            scale = min(Mm(150) / cx, Mm(100) / cy); cx, cy = int(cx * scale), int(cy * scale)
            ext.set("cx", str(cx)); ext.set("cy", str(cy))
            for e in shp.xpath(".//a:ext"): e.set("cx", str(cx)); e.set("cy", str(cy))
        pf = p.paragraph_format; pf.alignment = WD_ALIGN_PARAGRAPH.CENTER; pf.keep_with_next = True; pf.space_before = Pt(10); pf.space_after = Pt(0)
        pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
# paragraphs that name files are left-aligned (justified, the long file names stretch the word spacing); file names in Courier New
for st in d.styles:
    if st.name == "Verbatim Char":
        st.font.name = "Courier New"; st.font.size = Pt(10)
        rpr = st.element.get_or_add_rPr(); rf = rpr.find(qn("w:rFonts"))
        if rf is None: rf = OxmlElement("w:rFonts"); rpr.append(rf)
        for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"): rf.set(qn(a), "Courier New")
for p in d.paragraphs:
    if any(r.style is not None and r.style.name == "Verbatim Char" for r in p.runs):
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
# ---- fields: contents, list of tables, list of figures
body = d.element.body
def text_of(p): return "".join(t.text or "" for t in p.iter(qn("w:t")))
def mkrun(text=None, tab=False, fld=None, instr=None):
    r = OxmlElement("w:r")
    if fld: f = OxmlElement("w:fldChar"); f.set(qn("w:fldCharType"), fld); r.append(f)
    if instr:
        i = OxmlElement("w:instrText"); i.set(qn("xml:space"), "preserve"); i.text = instr; r.append(i)
    if tab: r.append(OxmlElement("w:tab"))
    if text is not None:
        t = OxmlElement("w:t"); t.set(qn("xml:space"), "preserve"); t.text = text; r.append(t)
    return r
def mkpara(style, text, page, first_instr=None, last=False):
    p = OxmlElement("w:p"); pPr = OxmlElement("w:pPr"); st = OxmlElement("w:pStyle"); st.set(qn("w:val"), style); pPr.append(st); p.append(pPr)
    if first_instr:
        p.append(mkrun(fld="begin")); p.append(mkrun(instr=first_instr)); p.append(mkrun(fld="separate"))
    p.append(mkrun(text)); p.append(mkrun(tab=True)); p.append(mkrun(str(page)))
    if last: p.append(mkrun(fld="end"))
    return p
def styleid(name):
    for s in d.styles:
        if s.name.lower() == name.lower(): return s.style_id
    raise KeyError(name)
def fill(slot_text, entries, instr, style_for):
    slot = next(p for p in body.iter(qn("w:p")) if text_of(p).strip() == slot_text)
    prev = slot
    for k, (lvl, text) in enumerate(entries):
        np_ = mkpara(styleid(style_for(lvl)), text, PAGES.get(text, "0"), instr if k == 0 else None, k == len(entries) - 1)
        prev.addnext(np_); prev = np_
    body.remove(slot)
heads, tcaps, fcaps = [], [], []
seen_main = False
for p in paras:
    sty = p.style.name
    if text_of(p._p).strip() == "§SECT§": seen_main = True
    if sty in ("Heading 1", "Heading 2") and seen_main: heads.append((1 if sty == "Heading 1" else 2, p.text.strip()))
    if sty == "Table Caption": tcaps.append((1, p.text.strip()))
    if sty == "Figure Caption": fcaps.append((1, p.text.strip()))
slot_toc = next(p for p in body.iter(qn("w:p")) if text_of(p).strip() == "§TOC§")
for title, key in ([("Title Page", "Title Page"), ("Chinese Abstract", "Chinese Abstract"), ("Abstract", "Abstract"), ("Contents", "Table of Contents"), ("List of Tables", "List of Tables"), ("List of Figures", "List of Figures")]):
    pp = OxmlElement("w:p"); pPr = OxmlElement("w:pPr"); st = OxmlElement("w:pStyle"); st.set(qn("w:val"), styleid("toc 1")); pPr.append(st)
    rp = OxmlElement("w:rPr"); b = OxmlElement("w:b"); b.set(qn("w:val"), "0"); rp.append(b); pPr.append(rp); pp.append(pPr)
    pp.append(mkrun(title)); pp.append(mkrun(tab=True)); pp.append(mkrun(PAGES.get("front:" + key, "i")))
    for r_ in pp.findall(qn("w:r")):
        rp_ = OxmlElement("w:rPr"); b_ = OxmlElement("w:b"); b_.set(qn("w:val"), "0"); rp_.append(b_); r_.insert(0, rp_)
    slot_toc.addprevious(pp)
fill("§TOC§", heads, r'TOC \o "1-2" \u', lambda l: "toc 1" if l == 1 else "toc 2")
fill("§LOT§", tcaps, r'TOC \t "Table Caption,1"', lambda l: "table of figures")
fill("§LOF§", fcaps, r'TOC \t "Figure Caption,1"', lambda l: "table of figures")
# ---- two page-number sections: front matter in lower-case Roman numerals (title page not printed), main text in Arabic from 1
final = body.find(qn("w:sectPr"))
# the cover and the title page are sections of their own: no footer, and the margins of YZU's templates (3.17 cm at the sides, 2.54 cm above and below); the binding margin applies from the abstract on
def plain_section(sp):
    for ref in sp.findall(qn("w:footerReference")): sp.remove(ref)
    pm = sp.find(qn("w:pgMar"))
    for k, v in (("top", 1440), ("bottom", 1440), ("left", 1797), ("right", 1797), ("footer", 0)): pm.set(qn("w:" + k), str(v))
    return sp
for slot_text in ("§COVER§", "§TITLE§"):
    sl = next(p for p in body.iter(qn("w:p")) if text_of(p).strip() == slot_text)
    for ch in list(sl): sl.remove(ch)
    pp_ = OxmlElement("w:pPr"); pp_.append(plain_section(copy.deepcopy(final))); sl.insert(0, pp_)
def pgnum(sp, fmt, start=None):
    for old in sp.findall(qn("w:pgNumType")): sp.remove(old)
    e = OxmlElement("w:pgNumType"); e.set(qn("w:fmt"), fmt)
    if start is not None: e.set(qn("w:start"), str(start))
    # pgNumType goes after pgMar in the schema order
    pm = sp.find(qn("w:pgMar")); pm.addnext(e)
front = copy.deepcopy(final)
pgnum(front, "lowerRoman", 2)
pgnum(final, "decimal", 1)
slot = next(p for p in body.iter(qn("w:p")) if text_of(p).strip() == "§SECT§")
for ch in list(slot): slot.remove(ch)
pPr = OxmlElement("w:pPr"); pPr.append(front); slot.insert(0, pPr)
# every text paragraph in the body is justified, as Prof. Kong asked (28 Oct #2400): also the boxed test and list items
for p in d.paragraphs:
    if p.style is not None and p.style.name in ("Block Text", "Compact") and p.text.strip():
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
# 29 Oct: keep the rows of each table (each panel is its own table) on one page where it fits, so a panel does not leave
# two rows alone on the next page; a table longer than a page still breaks where it must
for tbl in body.iter(qn("w:tbl")):
    trs = tbl.findall(qn("w:tr"))
    for tr in trs:
        trPr = tr.find(qn("w:trPr"))
        if trPr is None: trPr = OxmlElement("w:trPr"); tr.insert(0, trPr)
        if trPr.find(qn("w:cantSplit")) is None: trPr.append(OxmlElement("w:cantSplit"))
    prev = tbl.getprevious()   # the panel label or caption line just above a table stays with it
    if prev is not None and prev.tag == qn("w:p"):
        pPr = prev.find(qn("w:pPr"))
        if pPr is None: pPr = OxmlElement("w:pPr"); prev.insert(0, pPr)
        if pPr.find(qn("w:keepNext")) is None:
            ps = pPr.find(qn("w:pStyle")); kn = OxmlElement("w:keepNext")
            (ps.addnext(kn) if ps is not None else pPr.insert(0, kn))
    # Long variable tables must break between ordinary rows. Their panel labels
    # already keep with the following row; chaining every row overrides that.
    tbl_chars = sum(len(t_.text or "") for t_ in tbl.iter(qn("w:t")))
    lab_ = tbl.getprevious(); lab_t = "".join(x.text or "" for x in lab_.iter(qn("w:t"))) if lab_ is not None else ""
    cap_ = lab_.getprevious() if lab_ is not None else None; cap_t = "".join(x.text or "" for x in cap_.iter(qn("w:t"))) if cap_ is not None else ""
    first_panel = (lab_t.startswith("Panel A.") and cap_t.startswith("This table")) or (lab_t.startswith("This table") and len(trs) > 20)
    for tr in (trs[:3] if first_panel else trs[:-1] if (len(trs) <= 36 and tbl_chars <= 2000) else []):
        for p in tr.iter(qn("w:p")):
            pPr = p.find(qn("w:pPr"))
            if pPr is None: pPr = OxmlElement("w:pPr"); p.insert(0, pPr)
            if pPr.find(qn("w:keepNext")) is None:   # schema order: pStyle first, then keepNext
                ps = pPr.find(qn("w:pStyle")); kn = OxmlElement("w:keepNext")
                (ps.addnext(kn) if ps is not None else pPr.insert(0, kn))
# footnotes number 1 to n through the body: the reference file's per-section restart does nothing in Word (the body is one section)
# but makes LibreOffice print every footnote mark as 0 (29 Oct)
for fp in list(body.iter(qn("w:footnotePr"))): fp.getparent().remove(fp)
# 30 Oct: Chinese text in the front matter (the Chinese abstract body and keywords) in DFKai-SB, as on the cover and in the abstract heads;
# otherwise Word falls back to its own default Chinese font for runs whose eastAsia font is Times New Roman
_cjk = re.compile(r"[\u4e00-\u9fff\u3000-\u303f\uff00-\uffef]")
for p in d.paragraphs:
    if p.style is not None and p.style.name.startswith("Heading 1"): break
    if not _cjk.search(p.text): continue
    for r in p.runs:
        rPr = r._r.get_or_add_rPr(); rf = rPr.find(qn("w:rFonts"))
        if rf is None: rf = OxmlElement("w:rFonts"); rPr.insert(0, rf)
        if rf.get(qn("w:eastAsia")) in (None, "Times New Roman"): rf.set(qn("w:eastAsia"), "DFKai-SB")
# 2 Nov 2026 (her #381, #384): a table of 12 or more columns (the merged correlation matrix) gets a landscape section of its own, caption to table; page numbers continue
from docx.oxml.ns import qn as _qn
def _no_start(sp):
    for e in sp.findall(_qn("w:pgNumType")):
        if e.get(_qn("w:start")) is not None: del e.attrib[_qn("w:start")]
_prev_end = None
for _tb in [t for t in body.iter(_qn("w:tbl")) if len(t.findall(_qn("w:tblGrid") + "/" + _qn("w:gridCol"))) >= 9]:   # 2 Dec 2026: from 9 columns (Tables 4 and 6), was 12
    _cap = _tb.getprevious()
    while _cap is not None and not (_cap.tag == _qn("w:p") and "".join(x.text or "" for x in _cap.iter(_qn("w:t"))).startswith("Table ")): _cap = _cap.getprevious()
    if _cap is None: continue
    # 2 Dec 2026: the panels of one table (only paragraphs between the end of the last wide table and this caption) share one landscape section;
    # a portrait section between them left a blank page
    _x = _cap.getprevious(); _only_paras = True
    while _x is not None and _x is not _prev_end:
        if _x.tag != _qn("w:p") or _x.find(".//" + _qn("w:sectPr")) is not None: _only_paras = False; break
        _x = _x.getprevious()
    if _prev_end is not None and _x is _prev_end and _only_paras:
        _land = _prev_end.find(".//" + _qn("w:sectPr")); _prev_end.getparent().remove(_prev_end)
        _b2 = OxmlElement("w:p"); _p2 = OxmlElement("w:pPr"); _p2.append(_land); _b2.append(_p2); _tb.addnext(_b2); _prev_end = _b2
        continue
    _first = copy.deepcopy(final)                                    # ends the portrait section before the table; keeps the numbering start of the main text
    _land = copy.deepcopy(final); _no_start(_land)
    _pg = _land.find(_qn("w:pgSz")); _w, _h = _pg.get(_qn("w:w")), _pg.get(_qn("w:h")); _pg.set(_qn("w:w"), _h); _pg.set(_qn("w:h"), _w); _pg.set(_qn("w:orient"), "landscape")
    _start = _cap; _pv = _cap.getprevious()                           # 4 Dec 2026: a heading right above the caption moves to the landscape page with it (C.5 stood alone at a page foot)
    if _pv is not None and _pv.tag == _qn("w:p"):
        _ps = _pv.find(_qn("w:pPr") + "/" + _qn("w:pStyle"))
        if _ps is not None and (_ps.get(_qn("w:val")) or "").startswith("Heading"): _start = _pv
    _b1 = OxmlElement("w:p"); _p1 = OxmlElement("w:pPr"); _p1.append(_first); _b1.append(_p1); _start.addprevious(_b1)
    _b2 = OxmlElement("w:p"); _p2 = OxmlElement("w:pPr"); _p2.append(_land); _b2.append(_p2); _tb.addnext(_b2); _prev_end = _b2
    _no_start(final)                                                 # the rest of the document continues the page numbers
d.save(out + ".tmp")
d2 = docx.Document(out + ".tmp")
d2.save(out); os.remove(out + ".tmp")
print("wrote", out)
