"""Markdown for the condensed Word copy: reads the raw chapter files named on the command line and writes one Markdown stream to stdout.
Equations become centred paragraphs (style Equation, number at the right margin; plain text with real subscripts, so they show in every Word), subscripts in running text become subscripts, figure alt text is dropped so each caption prints once.
The notes and placeholders are removed by condense.py and the key sentences are bolded by boldkey.py, as in the condensed PDF (see build_condensed_docx.sh)."""
import re, sys
def sub(e):
    e = e.replace("β_V", "β~V~").replace("β_m", "β~m~")
    e = re.sub(r"([βγ])([0-9])", r"\1~\2~", e)                            # every numbered coefficient (5 Nov: was beta 1 to 4 only, so gamma 1, 2 and beta 5, 6 stayed flat)
    e = re.sub(r"_(i,t−1|it|pt|t|p)\b", lambda m: "~" + m.group(1) + "~", e)                       # p: the province index of equation (11) (29 Oct)
    e = re.sub(r"(?<![A-Za-z0-9_])(Indonesia|Type)_(i)(?![A-Za-z0-9_])", r"\1~\2~", e)
    return re.sub(r"\s{2,}", " ", e.strip())
def eq(m):
    body = sub(m.group(1)).replace("year effect", "year effect")
    return '\n::: {custom-style="Equation"}\n§T§' + body + "§T§(" + m.group(2) + ")\n:::\n"
t = sys.stdin.read()
t = re.sub(r"```\n(.+?)\s+\((\d+)\)\s*\n```", eq, t)
t = re.sub(r"^!\[[^]]*\]\(", "![](", t, flags=re.M)
t = t.replace("β_V", "β~V~").replace("β_m", "β~m~")
t = re.sub(r"(?<![A-Za-z0-9_`])([βγ])([0-9])(?![0-9])", r"\1~\2~", t)   # numbered coefficients in running text, as in the equations (5 Nov)
t = re.sub(r"(?<![A-Za-z0-9_/.`])([A-Za-zα-ωΑ-Ω])_(it|t|i,t−1)(?![A-Za-z0-9_])", r"\1~\2~", t)   # one-letter symbols, Greek included (δ_t)
t = re.sub(r"(?<![A-Za-z0-9_/.`])(YearsListed|Assets|Macro)_(it)(?![A-Za-z0-9_])", r"\1~\2~", t)   # named regressors with a platform-year index, in the text under equation (7)
t = re.sub(r"(?<![A-Za-z0-9_/.`])(IndonesiaRegion|Indonesia|Type)_(i)(?![A-Za-z0-9_])", r"\1~\2~", t)   # named regressors with a platform index, in equations (6) and (7)
t = re.sub(r"(?<![A-Za-z0-9_/.`])([A-Za-zα-ωε][A-Za-z0-9]*)_(p)(?![A-Za-z0-9_])", r"\1~\2~", t)
t = re.sub(r"(?<![A-Za-z0-9_/.`])([A-Za-zε][A-Za-z0-9]*)_(pt)(?![A-Za-z0-9_])", r"\1~\2~", t)   # province-year index of equation (10), in the equation's text (4 Dec: lnSales_pt printed with raw underscores in the 2 Dec build)   # province index of equation (11), in the text under it (29 Oct)
t = re.sub(r"(?<![A-Za-z0-9_/.`])((?:ln)?[A-Z][A-Za-z0-9]*)_(it|t|i)(?![A-Za-z0-9_])", r"\1~\2~", t)   # any named variable with its index in running text (29 Oct: none left as raw underscores)
sys.stdout.write(t)
