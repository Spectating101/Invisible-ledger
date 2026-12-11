"""Before and after of every changed paragraph between a commit and the working tree, for the abstract, Chapters 1 to 7 and the appendices.
Run from the repository root: python3 papers/thesis_2026-10/reading/build_changes_since.py BASE_COMMIT OUT.md
Inside the AFTER text, ~~struck~~ words were deleted and **bold** words were added. New and removed paragraphs are labelled; tables are abbreviated (a changed table is shown in its
new form). The lists of tables and the numbering follow the chapter files (Table 5.1 ..., not the YZU numbers). Nothing tracked is written."""
import difflib, os, re, subprocess, sys

BASE, OUT = sys.argv[1], sys.argv[2]
T = "papers/thesis_2026-10/"
FILES = [("Abstract", "abstract.md"), ("Chapter 1. Introduction", "ch1_introduction.md"), ("Chapter 2. Literature review", "ch2_literature.md"),
         ("Chapter 3. Framework and hypotheses", "ch3_framework.md"), ("Chapter 4. Data and methods", "ch4_data_methods.md"), ("Chapter 5. Results", "ch5_results.md"),
         ("Chapter 6. Discussion and policy implications", "drafts/ch6_draft_2026-10-14.md"), ("Chapter 7. Conclusion", "drafts/ch7_draft_2026-10-14.md"), ("Appendices", "appendix_notes.md")]

def before(path):
    if os.path.isdir(BASE): q = os.path.join(BASE, path); return open(q, encoding="utf8").read() if os.path.exists(q) else ""   # BASE may be a folder of saved copies
    r = subprocess.run(["git", "show", f"{BASE}:{T}{path}"], capture_output=True, text=True); return r.stdout if r.returncode == 0 else ""
def after(path): return open(T + path, encoding="utf8").read()
def blocks(body): return [b.strip() for b in re.split(r"\n\s*\n", body) if b.strip()]
def sections(text):
    parts = re.split(r"^(## .*)$", text, flags=re.M); out = [("0", "(opening)", blocks(parts[0]))]
    for i in range(1, len(parts), 2):
        h = parts[i][3:].strip(); m = re.match(r"(\d+\.\d+|Appendix [A-G])\b", h); out.append((m.group(1) if m else h, h, blocks(parts[i + 1])))   # sections are paired by their number
    return out
words = lambda s: re.findall(r"\S+", s)
def ratio(a, b): return difflib.SequenceMatcher(None, words(a), words(b), autojunk=False).ratio()
def tok(s): return re.findall(r"\n|\S+", s)
def marked(a, b):
    wa, wb = tok(a), tok(b); out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, wa, wb, autojunk=False).get_opcodes():
        if op == "equal": out.append(" ".join(wb[j1:j2]))
        else:
            if i2 > i1: out.append("~~" + " ".join(wa[i1:i2]).replace("~~", "") + "~~")
            if j2 > j1: out.append("**" + " ".join(wb[j1:j2]).replace("**", "") + "**")
    return re.sub(r" ?\n ?", "\n", " ".join(out))
def quote(b):
    lines = b.split("\n")
    if b.lstrip().startswith("|") and len(lines) > 6: lines = lines[:3] + [f"… (table of {len(lines) - 2} rows)"]
    return "\n".join("> " + l for l in lines)
def diff_blocks(a, b):
    out = []; sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal": continue
        A, B = a[i1:i2], b[j1:j2]; used = set(); pairs = {}
        for j, nb in enumerate(B):
            best, bi = 0.0, None
            for i, na in enumerate(A):
                if i in used or na.lstrip().startswith("|") != nb.lstrip().startswith("|"): continue
                r = ratio(na, nb)
                if r > best: best, bi = r, i
            if bi is not None and best >= 0.45: pairs[j] = bi; used.add(bi)
        placed = set()
        for j, nb in enumerate(B):
            if j in pairs:
                i = pairs[j]
                for ri in range(len(A)):
                    if ri < i and ri not in used and ri not in placed: out.append(("REMOVED", A[ri], None)); placed.add(ri)
                out.append(("CHANGED", A[i], nb))
            else: out.append(("NEW", None, nb))
        for ri in range(len(A)):
            if ri not in used and ri not in placed: out.append(("REMOVED", A[ri], None))
    return out

md = []; stats = {"CHANGED": 0, "NEW": 0, "REMOVED": 0}; per = []
for title, path in FILES:
    if os.path.isdir(BASE) and not os.path.exists(os.path.join(BASE, path)): continue   # only the files saved in the folder
    sb, sa = {k: (h, bl) for k, h, bl in sections(before(path))}, {k: (h, bl) for k, h, bl in sections(after(path))}
    if path == "ch3_framework.md" and "3.6" in sb and "3.6" not in sa and "3.5" in sb: sb["3.5"] = (sb["3.5"][0], sb["3.5"][1] + sb.pop("3.6")[1])   # 26 Oct: old 3.5 and 3.6 became one section
    keys = list(sa) + [k for k in sb if k not in sa]; body = []; n0 = sum(stats.values())
    for k in keys:
        hb, bb = sb.get(k, ("", [])); ha, ba = sa.get(k, ("", []))
        ch = diff_blocks(bb, ba)
        if not ch: continue
        sec = [f"### {ha or hb}" + ("   *(new section)*" if k not in sb else "") + ("   *(section removed)*" if k not in sa else ""), ""]
        for kind, x, y in ch:
            stats[kind] += 1
            if kind == "CHANGED": sec += ["**BEFORE**", "", quote(x), "", "**AFTER** (~~deleted~~, **added**)", "", quote(marked(x, y)) if not y.lstrip().startswith("|") else quote(y), ""]
            elif kind == "NEW": sec += ["**NEW**", "", quote(y), ""]
            else: sec += ["**REMOVED**", "", quote(x), ""]
        body += sec
    if body: md += [f"## {title}", ""] + body
    per.append((title, sum(stats.values()) - n0))
head = (f"# Changes since the baseline `{BASE}`: before and after\n\nEvery changed, new and removed paragraph of the abstract, Chapters 1 to 7 and the appendices. "
        f"In AFTER, ~~struck~~ words were deleted and **bold** words were added. Table and figure numbers are those of the chapter files (Table 5.1, not the YZU number).\n\n"
        f"**Counts:** {stats['CHANGED']} paragraphs changed, {stats['NEW']} new, {stats['REMOVED']} removed.\n\n" + "\n".join(f"- {t}: {n}" for t, n in per if n) + "\n\n---\n\n")
open(OUT, "w", encoding="utf8").write(head + "\n".join(md)); print(head.split("**Counts:**")[1].split("\n")[0], "| wrote", OUT)
