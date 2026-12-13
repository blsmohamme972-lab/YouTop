from sb import *
from atlas import *
from parts import lv_long, lv_morph, LVD, LVR, badge

svg = SVG("100 40 1300 880", DEFS + lv_long(LVD) + f"""
  <path id="jet" d="M452 400 C452 320 452 230 452 140" fill="none" stroke="#7F92D6" stroke-width="22" stroke-linecap="round" opacity=".8"/>
  {badge("b-m", 900, 300, "guideline medicines", "#2F7D5B", 340)}
  {badge("b-c", 900, 380, "resynchronization (CRT)", "#2F7D5B", 380)}
  {lab("l-f", 900, 620, ["the ventricle pulls the", "leaflets apart: functional MR"], (598, 620), "bad")}
  {lab("l-r", 900, 500, ["a smaller ventricle:", "less regurgitation"], cls="good")}
""")

save(18, "Treat the ventricle first", "18", [
 Q("The question. A sixty-five-year-old with ischaemic cardiomyopathy, an ejection fraction of thirty-five percent and one seventy percent in-stent stenosis, has severe functional mitral regurgitation. What is the best initial treatment?", "Severe **functional MR**, EF 35%: first treatment?"),
 A("The answer is {reveal}C. {state}Optimal medical therapy, considering cardiac resynchronization.", ["Chordal-sparing MVR and CABG", "Undersized ring and CABG", "Optimal medicines, consider CRT", "PCI, then edge-to-edge repair"], 2, "**C**."),
 DIV,
 D("The leak comes from the ventricle",
   "{f}In functional regurgitation the leaflets are normal. The dilated ventricle pulls them apart, and the valve leaks. {m}Guideline medicines, {c}and resynchronization when the ECG qualifies, remodel the ventricle. {r}As it shrinks, the leaflets meet better, and the regurgitation can fall a good deal.",
   svg,
   [show("#jet", "f", dur=0.6), show("#l-f", at=0.6, note="Functional MR."),
    show("#b-m", "m", pop=True), show("#b-c", "c", pop=True),
    *lv_morph(to, LVR, 2.0, cue="r", note="Remodelling: less regurgitation."), to("#jet", "r", attr={"stroke-width": 6}, dur=2.0), show("#l-r", "r", at=1.2)],
   hidden=["#jet", "#b-m", "#b-c", "#l-f", "#l-r"]),
 WN("{a}Surgery {d}or a transcatheter edge-to-edge repair is considered only if severe regurgitation and symptoms persist despite optimal therapy. {b}And one in-stent stenosis does not by itself call for bypass.",
    [W("a", "MVR or ring with CABG", "Only if MR **persists** on therapy."), W("d", "PCI and edge-to-edge", "**After** optimal therapy."), W("b", "CABG for one lesion", "**Not** by itself.")]),
 R("Take home. {a}Functional MR: treat the ventricle first. {answer}C.",
   [("a", "Functional MR: **GDMT ± CRT** first")],
   "C"),
])
