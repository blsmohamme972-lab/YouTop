from sb import *
from atlas import *

svg = SVG("-190 40 1120 920", heart() + f"""
  <ellipse id="nec" cx="500" cy="740" rx="56" ry="96" fill="#7C3A30" opacity=".55"/>
  <ellipse id="hole" cx="500" cy="740" rx="20" ry="30" fill="{MIX}" stroke="#6B4160" stroke-width="3"/>
  <path id="sh" d="M600 700 C560 720 530 734 500 740 C470 746 440 740 400 720" fill="none" stroke="none"/>
  <g id="patch"><ellipse cx="500" cy="740" rx="44" ry="110" fill="#FBF9F4" stroke="#6F6A60" stroke-width="4"/><ellipse cx="500" cy="740" rx="34" ry="96" {STITCH}/></g>
  <circle id="gap" cx="500" cy="634" r="13" fill="{MIX}" stroke="#C0392B" stroke-width="4"/>
  <path id="lk" d="M590 630 C560 632 530 634 500 634 C470 634 440 630 410 622" fill="none" stroke="none"/>
  {lab("l-h", -170, 130, ["The dead septum", "tears: blood crosses", "left to right"], cls="bad")}
  {lab("l-p", -170, 130, ["A patch covers it.", "The dead septum", "is left in place"], cls="good")}
  {lab("l-r", -170, 130, ["Stitches pull out", "of soft, dead muscle:", "up to 40% leak again"], (500, 634), "bad", frm=(60, 230))}
""")

save(128, "Post-infarction VSD", "128", [
 Q("The question. A sixty-two year old man has a ventricular septal defect after a heart attack. Which statement about surgery for it is correct?",
   "Surgery for a **post-infarction VSD**: which is correct?", facts=["62-year-old man", "Septal rupture after MI"]),
 A("The correct answer is {reveal}D. {state}Up to forty percent of patients have a residual ventricular septal defect after surgery.",
   ["Hospital mortality is 10-15%", "Extensive resection of necrotic muscle is mandatory", "An apical VSD is best closed by direct suture",
    "Up to 40% have a residual VSD after surgery", "Death after surgery is most often from haemorrhage"], 3,
   "Up to **40%** have a **residual VSD**."),
 DIV,
 D("A patch on soft muscle",
   "{h}After the infarct, the dead septum tears, and blood crosses from left to right. {p}At surgery a patch covers the hole. The dead septum is spared, not cut away. {r}But stitches hold poorly in soft, necrotic muscle. They pull through, and up to forty percent are left with a residual defect.",
   svg,
   [show("#nec", "h", opacity=0.55, dur=0.8), show("#hole", at=0.4, pop=True, note="Septal rupture: a left-to-right shunt."), flow("#sh", at=0.6, until="p", count=5, dur=1.4, color="#8E5C80", r=8), show("#l-h", at=0.3),
    show("#patch", "p", pop=True, note="Patch closure with the septum spared; no extensive resection."), hide("#l-h", dur=0.2), show("#l-p", at=0.3),
    show("#gap", "r", pop=True, note="Sutures hold poorly in necrotic muscle: residual VSD in up to 40%."), flow("#lk", at=0.5, count=4, dur=1.2, color="#8E5C80", r=6), hide("#l-p", dur=0.2), show("#l-r", at=0.3)],
   hidden=["#nec", "#hole", "#patch", "#gap", "#l-h", "#l-p", "#l-r"]),
 WN("{a}Hospital mortality is not ten to fifteen percent: it approaches forty. {b}Extensive resection is not needed: the patch spares the septum. {e}And the commonest death after surgery is heart failure, not bleeding.",
    [W("a", "Mortality 10-15%", "It approaches **40%**."), W("b", "Extensive resection", "Not required: the patch **spares the septum**."), W("e", "Death from haemorrhage", "Most deaths are from **heart failure**.")]),
 TB("Who dies early", "{s}The two main risks for early death are cardiogenic shock {v}and right ventricular dysfunction. {f}Later, heart failure is the commonest cause of death.",
    ["Risk", "Why it matters"],
    [ROW(["**Cardiogenic shock**", "main risk of early death"], "s"), ROW(["**RV dysfunction**", "main risk of early death"], "v"), ROW(["Heart failure", "commonest mode of death"], "f")]),
 R("Take home. {a}The patch spares the dead septum, and stitches hold poorly there. {answer}Up to forty percent have a residual defect.",
   [("a", "Patch, septum **spared**; sutures hold poorly")],
   "D · Residual VSD in up to **40%**"),
])
