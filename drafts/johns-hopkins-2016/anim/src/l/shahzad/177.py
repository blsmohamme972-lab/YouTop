from sb import *
from atlas import *

GY, GH = 260, 420
SC = 0.30   # a full bar is 30%
svg = SVG("-190 100 1240 780", gauge("pc", 40, GY, 120, GH, "#2D6CB0", "PCI", 0.02) + gauge("cb", 220, GY, 120, GH, "#C0392B", "CABG", 0.02)
  + gauge("ps", 560, GY, 120, GH, "#2D6CB0", "PCI", 0.02) + gauge("cs", 740, GY, 120, GH, "#C0392B", "CABG", 0.02) + f"""
  <text class="s" x="190" y="{GY + GH + 80}" text-anchor="middle">death, MI or stroke</text>
  <text class="s" x="710" y="{GY + GH + 80}" text-anchor="middle">stroke</text>
  <text id="v1" x="100" y="{GY - 20}" text-anchor="middle" style="font-size:34px;font-weight:700;fill:#2D6CB0">26.6%</text>
  <text id="v2" x="280" y="{GY - 20}" text-anchor="middle" style="font-size:34px;font-weight:700;fill:#C0392B">18.7%</text>
  <text id="v3" x="620" y="{GY - 20}" text-anchor="middle" style="font-size:34px;font-weight:700;fill:#2D6CB0">2.4%</text>
  <text id="v4" x="800" y="{GY - 20}" text-anchor="middle" style="font-size:34px;font-weight:700;fill:#C0392B">5.2%</text>
  {lab("l-t", -170, 150, ["FREEDOM: about 1900 diabetics, multivessel disease;", "drug-eluting stents or CABG; full medical therapy"], cls="")}
""")

save(177, "FREEDOM trial", "177", [
 Q("The question. FREEDOM compared drug-eluting stents with bypass grafting in diabetics with multivessel coronary disease. Which statement is correct?",
   "**FREEDOM**: diabetics, multivessel disease. Which is correct?"),
 A("The correct answer is {reveal}A. {state}The primary outcome was a composite of death from any cause, nonfatal infarction or nonfatal stroke.",
   ["Primary outcome: death, nonfatal MI or nonfatal stroke", "The primary outcome was commoner after CABG", "Five-year stroke rates were similar",
    "MI was higher after CABG", "Death rates were similar"], 0,
   "Primary outcome: **death, nonfatal MI, nonfatal stroke**."),
 DIV,
 D("Fewer events after grafting",
   "{t}About nineteen hundred diabetics with multivessel disease received drug-eluting stents or bypass grafts, all with full medical therapy. {m}The primary outcome, death, nonfatal infarction or nonfatal stroke, was commoner after PCI: 26.6 against 18.7 percent at five years. {s}Stroke was the one part that went the other way: 2.4 percent after PCI, 5.2 after bypass.",
   svg,
   [show("#l-t", "t", note="~1900 diabetics with multivessel CAD; DES vs CABG; optimal medical therapy."),
    to("#pcf", "m", attr=gset(GY, GH, 0.266 / SC), dur=1.6, note="Primary outcome at 5 years: 26.6% PCI vs 18.7% CABG."), to("#cbf", at=0.2, attr=gset(GY, GH, 0.187 / SC), dur=1.6), show("#v1, #v2", at=1.4),
    to("#psf", "s", attr=gset(GY, GH, 0.024 / SC), dur=1.2, note="Stroke: 2.4% PCI vs 5.2% CABG."), to("#csf", at=0.2, attr=gset(GY, GH, 0.052 / SC), dur=1.2), show("#v3, #v4", at=1.2)],
   hidden=["#v1", "#v2", "#v3", "#v4", "#l-t"]),
 TB("Where the benefit came from", "{a}Bypass grafting meant fewer infarctions {b}and fewer deaths from any cause. {c}Only stroke was more frequent after it.",
    ["Component", "CABG vs PCI"],
    [ROW(["Myocardial infarction", "**fewer** after CABG"], "a"), ROW(["Death from any cause", "**fewer** after CABG"], "b"), ROW(["Stroke", "**more** after CABG"], "c", hi=True)]),
 R("Take home. {a}In diabetics, grafting beat stents, at the price of more strokes. {answer}The primary outcome was death, nonfatal infarction or nonfatal stroke.",
   [("a", "CABG: fewer **MI and deaths**, more stroke")],
   "A · **Death, nonfatal MI, nonfatal stroke**"),
])
