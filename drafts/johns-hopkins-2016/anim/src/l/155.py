from sb import *
from atlas import lab, vol, DEFS
from parts import *

LVA = dict(LVD); LVA.update(wall="M176 300 C160 596 300 884 450 904 C600 884 740 596 724 300 Z", cav="M208 300 C196 566 318 850 450 866 C582 850 704 566 692 300 Z")
SCAR_A = "M262 610 C320 760 400 862 450 866 C500 862 580 760 638 610 C690 640 584 900 450 904 C316 900 210 640 262 610 Z"
svg = SVG("-40 30 1100 960", f"""
  {DEFS}{lv_long(LVD)}
  <path id="scar" class="neutral" d="{SCAR}"/>
  <g id="thr">{vol("M360 790 C400 760 500 760 540 790 C520 846 380 846 360 790 Z", "liver", lx=.4, ly=.3)}</g>
  <path id="fe" d="M450 780 C440 640 380 460 330 320 C310 240 300 160 300 60" fill="none" stroke="none"/>
  {badge("b-h", 770, 130, "heart failure", "#B4452F")}{badge("b-e", 770, 200, "EF below 40", "#B4452F")}{badge("b-s", 770, 270, "embolic stroke", "#B4452F")}{badge("b-g", 770, 340, "growing", "#B4452F")}
  {badge("b-x", 770, 470, "15% of surface", "#8A9099")}<path id="strike" d="M760 494 L1040 494" stroke="#25282D" stroke-width="6" stroke-linecap="round" fill="none"/>
  {lab("l-x", 770, 560, ["size alone:", "not a reason"], cls="s", lh=30)}
  {lab("l-a", -20, 880, ["aneurysm: a thin,", "bulging scar"], (330, 800), "", frm=(120, 850))}
""")
pre = [to("#pa", x=-70, y=20, dur=0.01), to("#pp", x=70, y=20, dur=0.01)]
save(155, "Complications of myocardial infarction", "31.5", [
 Q("The question. In patients with ventricular aneurysms, all of the following are indications for repair, except which?",
   "LV aneurysm: all are indications for repair, **except**:"),
 A("The correct answer is {reveal}E. {state}An aneurysm exceeding 15 percent of the left ventricular surface.",
   ["Symptoms of CHF", "Decreased LVEF <40 percent", "Embolic stroke in the setting of a left ventricular thrombus", "Increase in aneurysm size", "Aneurysm exceeding 15 percent of the LV surface"], 4,
   "An aneurysm is repaired for what it **does**, not for its **size**."),
 DIV,
 D("What the bulge does",
   "{a}After a large infarction, the scar thins and bulges: an aneurysm. {h}It takes blood without pumping it, so the heart fails, {e}and the ejection fraction falls below 40. {t}Blood lies still inside it and clots. A piece breaks off: an embolic stroke. {g}Or it keeps growing. Each of these is a reason to repair it. {x}Its size alone, 15 percent of the ventricle, is not.",
   svg,
   pre + lv_morph(to, LVA, 1.6, cue="a", note="A left ventricular aneurysm: thinned scar that bulges.") + [to("#scar", "a", attr={"d": SCAR_A}, dur=1.6, ease="power2.inOut"), show("#l-a", at=0.8),
    show("#b-h", "h", pop=True, note="Indications: symptoms of heart failure, ..."), show("#b-e", "e", pop=True, note="... an ejection fraction below 40 percent, ..."),
    show("#thr", "t", pop=True, note="... embolism from a thrombus in the aneurysm, ..."), flow("#fe", at=1.6, until="g", count=2, dur=2.0, color="#5A2E22", r=10), show("#b-s", at=2.0, pop=True), hide("#l-a", dur=0.2),
    pulse("#scar", "g", times=2, scale=1.04, note="... or an aneurysm that keeps growing."), show("#b-g", at=0.4, pop=True),
    show("#b-x", "x", pop=True, note="Size alone, such as 15 percent of the surface, is not an indication."), drw("#strike", at=1.0, dur=0.5), show("#l-x", at=1.4)],
   hidden=["#thr", "#b-h", "#b-e", "#b-s", "#b-g", "#b-x", "#l-x", "#l-a"]),
 P("The repair",
   "{a}The scar is excluded with a patch, which restores the shape of the ventricle. {b}Angina and ventricular arrhythmias are further indications.",
   [I("a", "A **patch** excludes the scar and restores the shape", icon="check"), I("b", "Also: **angina**, ventricular **arrhythmias**")]),
 R("Take home. {a}Failure, a low ejection fraction, emboli and growth are reasons to repair. {answer}An aneurysm exceeding 15 percent of the surface is not, by itself.",
   [("a", "Failure · EF below 40 · emboli · growth")],
   "E · **Size alone (15% of the surface)**"),
])
