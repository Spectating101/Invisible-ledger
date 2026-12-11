"""Italicizes the mathematical symbols in the YZU Word file (Prof. Kong's request on the 17 Sep proposal, comments 465 and 500, that mathematical symbols be set in italics).
Usage: python3 italic_symbols.py in.docx [out.docx]   (default: overwrites in.docx)

What counts as a symbol, and nothing else:
  1. a subscript run (the i, t, it of V_it) and the letter just before it;
  2. in equation paragraphs (style "Equation"): single letters that are not part of a word, and "MV";
  3. in running text and notes (not tables, headings or the cover): the symbols D E W V R N Y m f s standing alone, g before a bracket and its one-letter
     argument, and the i or t after the words platform, year, period.
Words such as ln, Indonesia, year effect and error stay upright. Table cells get rules 1 and 2 only, so column headings keep their plain form.
"""
import copy, re, sys
import docx
from docx.oxml.ns import qn
from docx.text.run import Run

SKIP_STYLES = ("Heading", "toc", "TOC", "Cover", "TP ", "Front", "Abstract Title", "Abstract Head", "Abstract Label", "Table Caption", "Figure Caption", "Title")
CAPS = "DEWVRNYX"
PREFIX = re.compile(r"(Appendix|Appendices|Table|Figure|Panel|Chapter|Section|Sections|Tables|Figures)\s$")
SYMBOL_PATTERNS = [
    (re.compile(r"(?<![\w’'.\-])([DEWVRNYX])(?![\w’'\-])"), 1, "cap"),
    (re.compile(r"(?<![\w’'.\-])([mfs])(?![\w’'.])"), 1, "low"),
    (re.compile(r"(?<![\w’'])(g)\(([A-Za-z])(?=[)/])"), (1, 2), "g"),
    (re.compile(r"\b(?:platform|year|period) ([it])\b"), 1, "idx"),
]
EQ_PATTERNS = [(re.compile(r"(?<![A-Za-z])([A-Za-zα-ωε])(?![A-Za-z])"), 1, "any"), (re.compile(r"(MV)"), 1, "mv")]

def is_sub(r): return r.find(qn("w:rPr")) is not None and r.find(qn("w:rPr")).find(qn("w:vertAlign")) is not None and r.find(qn("w:rPr")).find(qn("w:vertAlign")).get(qn("w:val")) == "subscript"
def tnode(r): return r.find(qn("w:t"))
def rtext(r): t = tnode(r); return t.text or "" if t is not None else ""

def set_text(r, s):
    t = tnode(r); t.text = s; t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")

def make_italic(r, flag):
    Run(r, None).italic = True if flag else None

def split(r, flags):
    """r: a run with one w:t; flags: list of (text, italic). The first segment reuses r (keeps a leading tab); others are copies."""
    segs = [(t, i) for t, i in flags if t]
    if not segs: return
    prev = r
    for n, (t, i) in enumerate(segs):
        if n == 0: cur = r
        else:
            cur = copy.deepcopy(r)
            for tab in cur.findall(qn("w:tab")): cur.remove(tab)
            prev.addnext(cur)
        set_text(cur, t)
        if i: make_italic(cur, True)
        elif cur.find(qn("w:rPr")) is not None and cur.find(qn("w:rPr")).find(qn("w:i")) is not None and n > 0: make_italic(cur, False)
        prev = cur

def spans_for(text, patterns, in_eq, para_text_before):
    out = []
    for rx, grp, kind in patterns:
        for m in rx.finditer(text):
            groups = grp if isinstance(grp, tuple) else (grp,)
            for g in groups:
                a, b = m.start(g), m.end(g)
                if kind in ("cap", "low") and PREFIX.search((para_text_before + text)[: len(para_text_before) + a][-14:]): continue
                if kind == "cap" and False: continue
                out.append((a, b))
    return sorted(set(out))

def process_paragraph(p, in_table):
    runs = [r for r in p.iter(qn("w:r")) if tnode(r) is not None]
    style = p.find(qn("w:pPr")).find(qn("w:pStyle")).get(qn("w:val")) if p.find(qn("w:pPr")) is not None and p.find(qn("w:pPr")).find(qn("w:pStyle")) is not None else ""
    is_eq = style == "Equation"
    skip = any(style.startswith(s.replace(" ", "")) or style.startswith(s) for s in SKIP_STYLES) or any(style.replace("-", "").startswith(s.replace(" ", "")) for s in SKIP_STYLES)
    changed = 0
    # rule 1: subscripts and the letter before
    for k, r in enumerate(runs):
        if is_sub(r):
            make_italic(r, True); changed += 1
            if k and not is_sub(runs[k - 1]):
                prev = runs[k - 1]; t = rtext(prev)
                if t and t[-1].isalpha() and (len(t) == 1 or not t[-2].isalpha() or t[-3:-1] == "g("):
                    split(prev, [(t[:-1], False), (t[-1], True)]); changed += 1
                elif t and t[-1].isalpha() and t[-2:] in ("MV",):
                    split(prev, [(t[:-2], False), (t[-2:], True)]); changed += 1
                elif t and re.search(r"(?<![\w])(Market|Type|Macro)$", t):   # 9 Nov: Market_t, Type_i, Macro_it are variables (her K223)
                    w = re.search(r"(Market|Type|Macro)$", t).group(1)
                    split(prev, [(t[:-len(w)], False), (w, True)]); changed += 1
    if skip or style == "": pass
    pats = EQ_PATTERNS if is_eq else ([] if in_table else SYMBOL_PATTERNS)
    if pats and not skip:
        before = ""
        for r in [r for r in p.iter(qn("w:r")) if tnode(r) is not None and not is_sub(r)]:
            t = rtext(r)
            sp = spans_for(t, pats, is_eq, before[-14:])
            if sp:
                segs, pos = [], 0
                for a, b in sp:
                    if a < pos: continue
                    segs += [(t[pos:a], False), (t[a:b], True)]; pos = b
                segs.append((t[pos:], False))
                if Run(r, None).italic: segs = [(x, True) for x, _ in segs]
                split(r, segs); changed += len(sp)
            before += t
    return changed


# ---- rule 4 (2 Nov 2026, her comment 85 and email point 6, which ask for every variable in italics in the text, tables and figures; her own sample draft italicizes
# variable names such as NumBuyers and Degree and leaves company names upright). Names from Table A1.
CAMEL = ("TransValueGrowth RevenueGrowth TakeRateGrowth MarketValueGrowth OnlineSalesGrowth SellerCountGrowth SalesPerBusinessGrowth CountLead TakeRateShare GrowthDivergence "
         "IncentiveRate TransValue TakeRate FeeRate EcoRatio SellerCount OnlineSales SalesPerBusiness CountGrowth EntryCeiling SampleGrowth MarketValue YearsListed "
         "TobinQ CashRatio Tangibility Payments lnSales lnSellers lnTradesPerSeller lnRows IndonesiaRegion EmergingMarket OnDemand GDPGrowth HouseholdGrowth PolicyRate DebtRatio lnWedge lnTransValue lnEcoRatio lnYearsListed lnAssets lnCount2022 lnEcomGMV SalesGrowth20to22 CountGrowth20to22 SampleGrowth20to22 lnCount2020 GrowthBeyondEntry").split()   # 4 Nov: Table C9 (provincial sales regression)
SINGLE = "Revenue Wedge Assets Travel Freelance Resale Inflation Age ROA CCI Unemployment Gap Controls".split()
CAMEL_RX = re.compile(r"(?<![\w])(" + "|".join(sorted(CAMEL, key=len, reverse=True)) + r")(?![\w])")
SINGLE_RX = re.compile(r"(?<![\w])(" + "|".join(SINGLE) + r")(?![\w])")
NAME_SKIP = ("Heading", "toc", "TOC", "Cover", "TP", "Front", "Abstract", "Title", "Bibliography", "Reference")

def name_pass(p, cell):
    """cell: None outside tables, else (row index, column index). Returns the number of names italicized."""
    runs = [r for r in p.iter(qn("w:r")) if tnode(r) is not None and not is_sub(r)]
    changed, before = 0, ""
    full = "".join(rtext(r) for r in runs)
    for r in runs:
        t = rtext(r)
        spans = [(m.start(1), m.end(1)) for m in CAMEL_RX.finditer(t)]
        for m in SINGLE_RX.finditer(t):
            a, b = m.start(1), m.end(1)
            if cell is not None:
                if re.sub(r"^\(\d+\)\s*", "", full.strip()) == m.group(1) and (cell[0] == 0 or cell[1] == 0): spans.append((a, b))
            else:
                prior = (before + t[:a]).rstrip()
                if m.group(1) == "Revenue" and (prior.endswith("Internal") or not prior or re.search(r"[.:?!]$", prior)): continue   # 9 Nov: the word revenue opening a sentence, and the Bureau of Internal Revenue, are not the variable
                nxt = t[b:].split()[:1]
                if prior and not re.search(r"[.:?!]$", prior) or (nxt and nxt[0] in ("is", "are", "equals", "and", "counts")) or (b == len(t) and prior): spans.append((a, b))   # 4 Nov 2026: a name that opens a sentence ("ROA and DebtRatio are...", "Age counts...") or stands before a subscript run ("Inflation_t")
        before += t
        if not spans or Run(r, None).italic: continue
        spans = sorted(set(spans)); segs, pos = [], 0
        for a, b in spans:
            if a < pos: continue
            segs += [(t[pos:a], False), (t[a:b], True)]; pos = b
        segs.append((t[pos:], False))
        split(r, segs); changed += len(spans)
    return changed

def italicize_names(d):
    n, body = 0, d.element.body
    for tbl in body.iter(qn("w:tbl")):
        for ri, tr in enumerate(tbl.findall(qn("w:tr"))):
            for ci, tc in enumerate(tr.findall(qn("w:tc"))):
                for p in tc.iter(qn("w:p")):
                    st = p.find(qn("w:pPr")).find(qn("w:pStyle")).get(qn("w:val")) if p.find(qn("w:pPr")) is not None and p.find(qn("w:pPr")).find(qn("w:pStyle")) is not None else ""
                    if not any(st.startswith(x) for x in NAME_SKIP): n += name_pass(p, (ri, ci))
    in_refs = False
    for p in list(body.iter(qn("w:p"))):
        ptxt = "".join(t.text or "" for t in p.iter(qn("w:t"))).strip()
        pst = p.find(qn("w:pPr")).find(qn("w:pStyle")).get(qn("w:val")) if p.find(qn("w:pPr")) is not None and p.find(qn("w:pPr")).find(qn("w:pStyle")) is not None else ""
        if pst.startswith("Heading"): in_refs = (ptxt == "References")
        elif in_refs and (p.findall(".//" + qn("w:drawing")) or pst.endswith("Caption")): in_refs = False
        if in_refs: continue                                                  # reference entries keep their titles upright
        if any(a.tag == qn("w:tc") for a in p.iterancestors()): continue      # table paragraphs were done above (not by id(): lxml proxies are recreated)
        st = p.find(qn("w:pPr")).find(qn("w:pStyle")).get(qn("w:val")) if p.find(qn("w:pPr")) is not None and p.find(qn("w:pPr")).find(qn("w:pStyle")) is not None else ""
        if any(st.replace(" ", "").startswith(x.replace(" ", "")) for x in NAME_SKIP): continue
        n += name_pass(p, None)
    return n

def main(src, dst=None):
    d = docx.Document(src); n = 0
    body = d.element.body
    table_ps = {id(p) for tbl in body.iter(qn("w:tbl")) for p in tbl.iter(qn("w:p"))}
    in_refs = False                                              # author initials in the References stay upright
    for p in list(body.iter(qn("w:p"))):
        ptxt = "".join(t.text or "" for t in p.iter(qn("w:t"))).strip()
        pst = p.find(qn("w:pPr")).find(qn("w:pStyle")).get(qn("w:val")) if p.find(qn("w:pPr")) is not None and p.find(qn("w:pPr")).find(qn("w:pStyle")) is not None else ""
        if pst.startswith("Heading"): in_refs = (ptxt == "References")
        elif in_refs and (p.findall(".//" + qn("w:drawing")) or pst.endswith("Caption")): in_refs = False
        if in_refs: continue
        n += process_paragraph(p, id(p) in table_ps)
    k = italicize_names(d)
    d.save(dst or src); print(f"italic_symbols: {n} symbol runs and {k} variable names italicized in {dst or src}")

if __name__ == "__main__":
    main(*sys.argv[1:3])
