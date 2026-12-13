from sb import *
from atlas import *
from parts import lv_long, LVN, SCAR

svg = SVG("100 40 1240 960", lv_long(LVN) + f"""
  <path id="scar" class="neutral" d="{SCAR}"/>
  <path id="loop" d="M300 660 C340 600 420 620 420 680 C420 740 340 760 300 720 C280 700 280 680 300 660" fill="none" stroke="#C0392B" stroke-width="6" stroke-dasharray="10 8"/>
  <path id="cath" d="M1100 160 C900 200 700 260 560 400 C480 480 420 560 400 640" fill="none" stroke="#565A61" stroke-width="7" stroke-linecap="round"/>
  {lab("l-s", 780, 560, ["a healed scar: tachycardia", "circles at its border"], (360, 690), "bad")}
  {lab("l-i", 780, 760, ["inducible at EP study:", "an indication to operate"], cls="good")}
""")

save(148, "Surgery for ventricular tachycardia", "148", [
 Q("The question. A seventy-seven-year-old with a healed infarction has a ventricular arrhythmia that drugs cannot control. Which statements are true?", "Refractory **VT** after an old MI: which are true?"),
 A("The answers are {reveal}B, C and D. {state}Inducible at study: operate; but not after a recent infarction, nor with ventricular failure.",
   ["Catheter DC ablation likely succeeds", "Inducible at EP study: operate", "Recent MI: contraindication", "Ventricular failure: contraindication", "Monomorphic VT least resectable"], [1, 2, 3], "**B, C, D**."),
 DIV,
 D("A circuit at the scar",
   "{s}After a healed infarction, the tachycardia circles around the border of the scar. {i}If it can be started at an electrophysiological study, it can be mapped, and the book holds that this is an indication to operate.",
   svg,
   [show("#scar", "s", dur=0.6), drw("#loop", at=0.4, dur=1.0), to("#loop", at=1.4, attr={"stroke-dashoffset": -72}, dur=1.2, repeat=2, note="Re-entry at the scar border."), show("#l-s", at=0.6),
    drw("#cath", "i", dur=1.2, note="Inducible at EP study."), show("#l-i", at=0.8)],
   hidden=["#scar", "#loop", "#cath", "#l-s", "#l-i"]),
 P("When not to operate",
   "{r}A recent infarction is a contraindication. {f}So is severe ventricular failure. {m}And monomorphic tachycardia is the form most suited to resection, while catheter shock ablation had a low success rate.",
   [I("r", "Recent MI", "contraindication", "bad"), I("f", "Ventricular failure", "contraindication", "bad"), I("m", "Monomorphic VT", "most resectable", "good")]),
 R("Take home. {a}Inducible, healed, and a working ventricle. {answer}B, C and D.",
   [("a", "VT surgery: **inducible**, not recent MI or failure")],
   "B, C, D"),
])
