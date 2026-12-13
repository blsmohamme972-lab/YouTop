from sb import *
from atlas import *
from parts import lv_long, lv_morph, LVD, SCAR
SCAR_A = "M262 610 C320 760 400 862 450 866 C500 862 580 760 638 610 C690 640 584 900 450 904 C316 900 210 640 262 610 Z"
LVA = dict(LVD); LVA.update(wall="M176 300 C160 596 300 884 450 904 C600 884 740 596 724 300 Z", cav="M208 300 C196 566 318 850 450 866 C582 850 704 566 692 300 Z")

svg = SVG("100 40 1200 1000", DEFS + lv_long(LVD) + f"""
  <path id="scar" class="neutral" d="{SCAR}"/>
  <g id="arrs" fill="#C0392B" stroke="#C0392B" stroke-width="8" stroke-linecap="round"><path d="M450 924 L450 966"/><path d="M430 960 L450 990 L470 960 Z"/><path d="M310 880 L284 912"/><path d="M268 902 L264 936 L294 922 Z"/><path d="M590 880 L616 912"/><path d="M632 902 L636 936 L606 922 Z"/></g>
  {lab("l-o", 840, 300, ["the artery closes,", "with no collaterals:", "a transmural scar"], cls="bad")}
  {lab("l-a", 840, 300, ["the thin scar bulges:", "an aneurysm. It stops", "growing by ~6 months"], cls="hl")}
  {lab("l-d", 840, 300, ["in systole the scar", "bulges OUT while the", "rest squeezes in:", "dyskinesia, a worse", "outcome"], cls="bad")}
""")

save(131, "Left ventricular aneurysm", "131", [
 Q("The question. A sixty-two year old man has a left ventricular aneurysm. Which statement about left ventricular aneurysm is correct?",
   "Which is correct about a **left ventricular aneurysm**?"),
 A("The correct answer is {reveal}D. {state}Dyskinesia is associated with an adverse outcome.",
   ["Extensive collaterals are a prerequisite", "Aneurysms expand indefinitely", "RV function is preserved",
    "Dyskinesia is associated with adverse outcome", "Aneurysm size does not affect survival"], 3,
   "**Dyskinesia** carries the worse outcome."),
 DIV,
 D("A scar that bulges the wrong way",
   "{o}When an artery closes completely and there are no collaterals, the infarct is transmural. {a}The thin scar bulges into an aneurysm, which usually stops growing after about six months. {d}In systole, the rest of the ventricle squeezes in, but the scar bulges outward. That paradoxical movement is dyskinesia, and it carries the adverse outcome. A scar that simply does not move, akinesia, does not.",
   svg,
   [show("#scar", "o", note="Total occlusion without collaterals: transmural infarct."), show("#l-o", at=0.3)]
   + lv_morph(to, LVA, 1.6, cue="a", note="Aneurysm: enlargement stops after about 6 months.") + [to("#scar", "a", attr={"d": SCAR_A}, dur=1.6, ease="power2.inOut"), hide("#l-o", dur=0.2), show("#l-a", at=0.4),
    hide("#l-a", "d", dur=0.2), show("#l-d", at=0.3, note="Dyskinesia: paradoxical systolic bulging, adverse outcome."), show("#arrs", at=0.5), pulse("#scar", at=0.6, times=4, scale=1.05)],
   hidden=["#scar", "#arrs", "#l-o", "#l-a", "#l-d"]),
 WN("{a}Collaterals protect; they are not needed. {b}Growth stops by about six months. {c}The right ventricle is usually impaired. {e}And a larger aneurysm means more deaths without surgery.",
    [W("a", "Collaterals needed", "Aneurysms form when collaterals are **absent**."), W("b", "Grows forever", "Usually stops by about **6 months**."),
     W("c", "RV preserved", "The RV is usually **impaired**."), W("e", "Size irrelevant", "Larger size: **higher risk** of death.")]),
 R("Take home. {a}No collaterals, a transmural scar, an aneurysm that stops growing at six months. {answer}When it bulges out in systole, the outlook is worse.",
   [("a", "Akinesia: still · Dyskinesia: **bulges out**")],
   "D · **Dyskinesia**: adverse outcome"),
])
