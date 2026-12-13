from sb import *
from atlas import *

svg = SVG("60 60 1180 900", DEFS + root(j=50) + f"""
  <g id="yp"><path {PATCH} d="M398 300 L430 300 L440 520 L410 560 L398 470 Z"/><path {PATCH} d="M470 300 L502 300 L502 470 L490 560 L462 520 Z"/></g>
  {lab("l-n", 760, 380, ["a thick ridge at the", "sinotubular junction,", "not a membrane"], (502, 410), "bad")}
  {lab("l-p", 760, 620, ["patch enlargement,", "into the sinuses"], (480, 460), "good")}
""")

save(45, "Supravalvular aortic stenosis", "45", [
 Q("The question. Which statements about supravalvular aortic stenosis are true?", "**Supravalvular AS**: which are true?"),
 A("The answers are {reveal}C and D. {state}The diffuse form can narrow the arch branches, and after a discrete repair, reoperation is rare unless the valve is abnormal.",
   ["Repair only above 75 mmHg", "Simple membrane excision suffices", "Diffuse form can obstruct arch branches", "Reoperation rare unless the valve is abnormal"], [2, 3], "**C** and **D**."),
 DIV,
 D("A waist above the sinuses",
   "{n}Supravalvular stenosis narrows the aorta just above the sinuses, often in Williams syndrome. It is a thickening of the wall, not a membrane. {p}So it is repaired by patch enlargement of the aorta, not by simple excision. After a discrete repair, reoperation is rare, unless the valve itself is abnormal.",
   svg,
   [show("#l-n", "n", at=0.2, note="Hourglass narrowing at the sinotubular junction."), pulse("#root", at=0.4, times=2, scale=1.02),
    show("#yp", "p", dur=0.8, note="Patch aortoplasty into the sinuses."), show("#l-p", at=0.6)],
   hidden=["#yp", "#l-n", "#l-p"]),
 CMP("Discrete or diffuse",
   "{d}The discrete form is a short waist. {f}The diffuse form involves the whole ascending aorta and arch, and can narrow the arch branches.",
   SIDE("d", "Discrete", "good", ["A short waist", "Patch repair", "Reoperation **rare**"]),
   SIDE("f", "Diffuse", "bad", ["Whole ascending aorta and arch", "Can narrow **arch branches**"])),
 WN("{a}Repair is advised well below seventy-five: about fifty, or with symptoms.",
    [W("a", "Only above 75 mmHg", "About **50**, or symptoms.")]),
 R("Take home. {a}A thick waist, widened with a patch; the diffuse form reaches the branches. {answer}C and D.",
   [("a", "Patch it; **diffuse form** hits the branches")],
   "C, D"),
])
