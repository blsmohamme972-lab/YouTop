from sb import *
from atlas import *

GY, GH = 260, 420
def bar(i, x, col, lbl, frac):
    return gauge(i, x, GY, 120, GH, col, lbl, frac)
svg = SVG("-190 100 1120 760", bar("pc", 40, "#2D6CB0", "PCI", 0.02) + bar("cb", 220, "#C0392B", "CABG", 0.02) + f"""
  <text id="v1" x="100" y="{GY - 20}" text-anchor="middle" style="font-size:34px;font-weight:700;fill:#2D6CB0">36.9%</text>
  <text id="v2" x="280" y="{GY - 20}" text-anchor="middle" style="font-size:34px;font-weight:700;fill:#C0392B">31.0%</text>
  <path id="ns" d="M100 200 L100 180 L280 180 L280 200" fill="none" stroke="#4E545B" stroke-width="4"/><text id="nst" x="190" y="168" text-anchor="middle" class="s">not significant</text>
  <g id="t-r"><rect x="460" y="300" width="420" height="140" rx="24" fill="#2D6CB0"/><text x="670" y="360" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#FBF9F4">repeat procedures</text><text x="670" y="408" text-anchor="middle" style="font-size:28px;fill:#FBF9F4">more after PCI</text></g>
  <g id="t-s"><rect x="460" y="480" width="420" height="140" rx="24" fill="#C0392B"/><text x="670" y="540" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#FBF9F4">stroke</text><text x="670" y="588" text-anchor="middle" style="font-size:28px;fill:#FBF9F4">more after CABG</text></g>
  {lab("l-t", -170, 820, ["SYNTAX, left main,", "5 years: MACCE"], cls="")}
""")
for k, v in {}.items(): pass

save(120, "SYNTAX trial: left main disease", "120", [
 Q("The question. At five years in the SYNTAX trial's left main group, what was found?",
   "SYNTAX, **left main**, at **5 years**: what was found?"),
 A("The correct answer is {reveal}E. {state}No difference in overall MACCE between the groups.",
   ["More MACCE after CABG, low scores", "More MACCE after PCI, intermediate scores", "Similar MACCE, high scores", "More MACCE after CABG, high scores", "No overall difference in MACCE"], 4,
   "**No overall difference** in MACCE."),
 DIV,
 D("Similar overall, different in parts",
   "{t}In the left main group of SYNTAX, at five years, {m}major adverse cardiac and cerebrovascular events were 36.9% after PCI and 31.0% after CABG: not a significant difference. {r}Repeat revascularisation was more frequent after PCI. {s}Stroke was more frequent after CABG.",
   svg,
   [show("#l-t", "t", note="SYNTAX left main cohort (705 patients), 5-year results."),
    to("#pcf", "m", attr=gset(GY, GH, 0.369), dur=1.6, note="MACCE 36.9% PCI vs 31.0% CABG (p = NS)."), to("#cbf", at=0.2, attr=gset(GY, GH, 0.31), dur=1.6), show("#v1, #v2", at=1.4), show("#ns, #nst", at=1.8),
    show("#t-r", "r", pop=True, note="Repeat revascularisation: significantly higher after PCI."),
    show("#t-s", "s", pop=True, note="Stroke: significantly higher after CABG.")],
   hidden=["#v1", "#v2", "#ns", "#nst", "#t-r", "#t-s", "#l-t"]),
 TB("By SYNTAX score",
   "{a}With low and intermediate scores, MACCE was similar. {b}With high scores, of 33 or more, it was significantly higher after PCI. So 'similar at high scores' is the tempting wrong option.",
   ["Score", "MACCE"],
   [ROW(["Low (0-22)", "similar"], "a"), ROW(["Intermediate (23-32)", "similar"]), ROW(["High (≥ 33)", "**higher after PCI**"], "b", hi=True)]),
 R("Take home. {a}Overall, PCI and CABG were level for left main disease at five years. {answer}No overall difference in MACCE.",
   [("a", "PCI: more **repeat procedures**; CABG: more **stroke**")],
   "E · **No overall difference**"),
])
