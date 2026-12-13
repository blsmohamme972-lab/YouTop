from sb import *
from atlas import *
from parts import lv_long, lv_morph, LVD, SCAR
from spasm import ste

SCAR_A = "M262 610 C320 760 400 862 450 866 C500 862 580 760 638 610 C690 640 584 900 450 904 C316 900 210 640 262 610 Z"
LVA = dict(LVD); LVA.update(wall="M176 300 C160 596 300 884 450 904 C600 884 740 596 724 300 Z", cav="M208 300 C196 566 318 850 450 866 C582 850 704 566 692 300 Z")
svg = SVG("100 40 1240 1000", DEFS + lv_long(LVD) + f"""
  <path id="scar" class="neutral" d="{SCAR}"/>
  <path id="st" d="{ste(780, 900, 420, 3)}" fill="none" stroke="#25282D" stroke-width="5" stroke-linejoin="round"/>
  {lab("l-o", 820, 200, ["the LAD closes with no", "collaterals: the whole", "anteroapical wall dies"], (450, 840), "bad")}
  {lab("l-a", 820, 420, ["it thins and bulges:", "an aneurysm"], (450, 880), "bad")}
  {lab("l-s", 820, 640, ["ST elevation that", "persists for weeks"], cls="hl")}
""")

save(61, "Left ventricular aneurysm", "61", [
 Q("The question. Which statements about left ventricular aneurysm are correct?", "**LV aneurysm**: which are correct?"),
 A("The answers are {reveal}B, D and E. {state}Absent collaterals favour it, repair can improve valve function, and persistent ST elevation suggests it.",
   ["Commonly causes systemic embolism", "Absent collaterals favour it", "Posterobasal more common than anteroapical", "Repair can improve valve dysfunction", "Persistent ST elevation suggests it"], [1, 3, 4],
   "**B, D, E**."),
 DIV,
 D("A wall that dies whole",
   "{o}When the anterior descending closes and there are no collaterals, the whole anteroapical wall dies. {a}It thins and bulges: an aneurysm. {s}The ST segments stay elevated for weeks. {m}Repair can restore the ventricle's shape, and improve mitral regurgitation from the distorted ventricle.",
   svg,
   [show("#scar", "o", note="Occlusion without collaterals: transmural infarct."), show("#l-o", at=0.3)]
   + lv_morph(to, LVA, 1.6, cue="a", note="Thinning and bulging: an anteroapical aneurysm.") + [to("#scar", "a", attr={"d": SCAR_A}, dur=1.6, ease="power2.inOut"), show("#l-a", "a", at=0.8),
    drw("#st", "s", dur=1.6, note="Persistent ST elevation suggests an aneurysm."), show("#l-s", at=0.6)]
   + lv_morph(to, LVD, 1.6, cue="m", note="Repair can improve associated mitral regurgitation."),
   hidden=["#scar", "#st", "#l-o", "#l-a", "#l-s"]),
 WN("{a}Systemic embolism is uncommon, despite clot in the aneurysm. {c}Anteroapical aneurysms are far more common than posterobasal ones.",
    [W("a", "Systemic embolism common", "**Uncommon**."), W("c", "Posterobasal more common", "**Anteroapical** is far more common.")]),
 R("Take home. {a}No collaterals, a whole wall lost, ST that stays up. {answer}B, D and E.",
   [("a", "Anteroapical, **no collaterals**, ST stays up")],
   "B, D, E"),
])
