from sb import *
from atlas import *

L0, _ = cusp_d(450, 640, 78, "closed")
DROP = "M372 640 C356 700 320 730 270 712"
svg = SVG("-60 60 1000 900", f"""
  <path d="M-40 600 L230 600 L230 890 L-40 890 Z" fill="#D6E0F2"/>
  <text class="mono" x="-30" y="630">RIGHT VENTRICLE</text>
  {root(p='<path id="hole" d="M218 660 L376 652 L380 770 L218 770 Z" fill="#D6E0F2"/>')}
  <text class="mono" x="560" y="880">LEFT VENTRICLE</text>
  <path id="lk" d="M430 420 C420 520 400 600 390 660 C380 720 420 780 450 860" fill="none" stroke="none"/>
  <g id="pat"><rect x="200" y="648" width="34" height="130" rx="10" fill="#F1E6CB" stroke="#8C7A46" stroke-width="5"/><path d="M204 660 L230 660 M204 712 L230 712 M204 764 L230 764" {STITCH}/></g>
  {lab("l-d", 600, 700, ["A subarterial VSD:", "a hole right under", "the aortic valve"], (300, 710), "", frm=(590, 690))}
  {lab("l-c", 600, 700, ["the right coronary cusp", "loses its support,", "sags into it, and leaks"], (330, 700), "bad", frm=(590, 690))}
  {lab("l-p", 600, 700, ["Close the defect:", "the cusp has its", "support again"], cls="good")}
""")

save(93, "Subarterial VSD with aortic regurgitation", "93", [
 Q("The question. A 15-year-old boy has a subarterial ventricular septal defect and mild aortic regurgitation. What is the best plan?",
   "**Subarterial VSD** with **mild AR** in a 15-year-old. Best plan?"),
 A("The correct answer is {reveal}A. {state}Close the VSD.",
   ["Close the VSD", "Close the VSD and repair the aortic valve", "Close the VSD and replace the aortic valve", "Close the VSD and do a Ross procedure", "Six-monthly follow-up with TOE"], 0,
   "Just **close the VSD**."),
 DIV,
 D("A cusp that lost its support",
   "{d}A subarterial ventricular septal defect lies in the outlet septum, directly under the arterial valves. {c}The right coronary cusp has no support at its edge, and it sags into the defect, so the valve begins to leak. {p}With only mild regurgitation, close the defect and nothing more. The cusp gets its support back, and the leak stops getting worse.",
   svg,
   [pulse("#hole", "d", times=2, scale=1.0, note="Doubly committed subarterial VSD in the outlet septum."), show("#l-d", at=0.3),
    to("#rootL path", "c", attr={"d": DROP}, dur=1.8, note="Right coronary cusp prolapse into the defect: aortic regurgitation."), flow("#lk", at=1.0, until="p", count=5, dur=1.6, color="#C0392B", r=9), hide("#l-d", dur=0.2), show("#l-c", at=0.3),
    show("#pat", "p", pop=True, note="VSD closure restores cusp support and halts progression."), to("#rootL path", at=0.4, attr={"d": L0}, dur=1.4), hide("#l-c", dur=0.2), show("#l-p", at=0.3)],
   hidden=["#pat", "#l-d", "#l-c", "#l-p"]),
 WN("Why not the others? {b}Repairing or replacing the valve, or a Ross procedure, is more than a mild leak needs. {e}Watching alone is wrong too: a long-standing leak with this defect can end in valve replacement.",
    [W("b", "B, C, D · valve surgery", "too much for **mild** AR"), W("e", "E · follow-up only", "the leak **progresses**")]),
 R("Take home. {a}Give the cusp its support back early. {answer}With mild AR, close the VSD alone.",
   [("a", "Subarterial VSD + mild AR: **close the VSD**")],
   "A · **Close the VSD**"),
])
