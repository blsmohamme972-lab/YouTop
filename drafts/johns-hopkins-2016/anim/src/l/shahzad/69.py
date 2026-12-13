from sb import *
from atlas import *
from parts import lv_long, lv_morph, LVD, SCAR
SCAR_A = "M262 610 C320 760 400 862 450 866 C500 862 580 760 638 610 C690 640 584 900 450 904 C316 900 210 640 262 610 Z"

LVA = dict(LVD); LVA.update(wall="M176 300 C160 596 300 884 450 904 C600 884 740 596 724 300 Z", cav="M208 300 C196 566 318 850 450 866 C582 850 704 566 692 300 Z")
BX = 790
svg = SVG("100 40 1060 900", DEFS + lv_long(LVD) + f"""
  <path id="scar" class="neutral" d="{SCAR}"/>
  <rect id="b1" x="{BX}" y="{760 - 400}" width="70" height="400" rx="10" fill="#C0392B"/><rect id="b2" x="{BX + 110}" y="{760 - 80}" width="70" height="80" rx="10" fill="#8F8A80"/>
  <text class="s" x="{BX + 35}" y="800" text-anchor="middle">after</text><text class="s" x="{BX + 35}" y="830" text-anchor="middle">rupture</text>
  <text class="s" x="{BX + 145}" y="800" text-anchor="middle">infarct</text><text class="s" x="{BX + 145}" y="830" text-anchor="middle">alone</text>
  <text id="t1" x="{BX + 35}" y="{740 - 400}" text-anchor="middle" style="font-size:34px;font-weight:700;fill:#C0392B">35-68%</text><text id="t2" x="{BX + 145}" y="{740 - 80}" text-anchor="middle" style="font-size:34px;font-weight:700;fill:#6A665E">12%</text>
  {lab("l-t", 780, 130, ["a large, transmural", "infarct: 26% of", "the wall"], cls="bad")}
  {lab("l-a", 780, 130, ["survivors: the scar", "bulges into an", "aneurysm"], cls="hl")}
""")

save(69, "Post-infarction VSD", "69", [
 Q("The question. Which statement about ventricular septal rupture after myocardial infarction is correct?",
   "Which is correct about **post-infarction septal rupture**?"),
 A("The correct answer is {reveal}C. {state}Ventricular aneurysm forms more often in survivors of septal rupture than after an isolated infarct.",
   ["Serpiginous rupture is common after LAD occlusion", "The infarct is mainly subendocardial", "Aneurysm forms more often in survivors of septal rupture",
    "The extent of coronary disease decides early outcome", "Two-thirds have functional mitral insufficiency"], 2,
   "Survivors of rupture develop **aneurysms** more often."),
 DIV,
 D("A big scar, and a bulge",
   "{t}The infarct behind a septal rupture is transmural and large: on average a quarter of the left ventricular wall, against fifteen percent in other infarcts. {a}So in the few who survive, the scar thins and bulges into an aneurysm: in thirty-five to sixty-eight percent, against twelve percent after an infarct alone.",
   svg,
   [pulse("#scar", "t", times=2, scale=1.02, note="Transmural, extensive infarction: about 26% of the LV wall."), show("#l-t", at=0.3)]
   + lv_morph(to, LVA, 1.6, cue="a", note="Ventricular aneurysm in 35-68% of survivors, against 12%.") + [to("#scar", "a", attr={"d": SCAR_A}, dur=1.6, ease="power2.inOut"), hide("#l-t", dur=0.2), show("#l-a", at=0.4), show("#b1", at=1.0, dur=0.6), show("#t1", at=1.4), show("#b2", at=1.8, dur=0.6), show("#t2", at=2.2)],
   hidden=["#b1", "#b2", "#t1", "#t2", "#l-t", "#l-a"]),
 TB("Where it breaks", "{a}Sixty percent are antero-apical, after an L A D occlusion, and are simple holes. {b}Twenty to forty percent are posterior, after an inferior infarct, and are complex and serpiginous.",
    ["Site", "Share", "Defect"],
    [ROW(["Antero-apical (LAD)", "≈60%", "simple, direct"], "a"), ROW(["Posterior (inferior MI)", "20-40%", "complex, **serpiginous**"], "b")]),
 R("Take home. {a}A large transmural scar is the setting. {answer}Aneurysms form more often after septal rupture than after an infarct alone.",
   [("a", "Survivors: aneurysm **35-68%** vs 12%")],
   "C · **More aneurysms** after rupture"),
])
