from sb import *

FL0, FL1 = "M160 130 C160 300 160 520 160 690", "M160 130 C82 300 82 520 160 690"
FR0, FR1 = "M280 130 C280 300 280 520 280 690", "M280 130 C358 300 358 520 280 690"
FU0 = "M160 130 C160 300 160 520 160 690 L280 690 C280 520 280 300 280 130 Z"
FU1 = "M160 130 C82 300 82 520 160 690 L280 690 C358 520 358 300 280 130 Z"
SW0 = "M620 130 L620 330 C620 350 620 390 620 410 C620 430 620 470 620 490 L620 690"
SW1 = "M620 130 L620 330 C670 296 764 326 764 410 C764 494 670 524 620 490 L620 690"
SL0 = "M500 130 L500 690 L620 690 L620 490 C620 470 620 430 620 410 C620 390 620 350 620 330 L620 130 Z"
SL1 = "M500 130 L500 690 L620 690 L620 490 C670 524 764 494 764 410 C764 326 670 296 620 330 L620 130 Z"
WALL = 'fill="none" stroke="#C98A8A" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"'

svg = SVG("50 90 790 740", f"""
  <path id="fu" d="{FU0}" fill="#5E1418"/>
  <path id="fl" d="{FL0}" {WALL}/><path id="fr" d="{FR0}" {WALL}/>
  <path id="sl" d="{SL0}" fill="#5E1418"/>
  <path d="M500 130 L500 690" {WALL}/><path id="sw" d="{SW0}" {WALL}/>
  <g id="infl"><circle cx="622" cy="372" r="9" fill="#FFD166"/><circle cx="618" cy="410" r="9" fill="#FFD166"/><circle cx="622" cy="448" r="9" fill="#FFD166"/></g>
  <g id="burst"><rect x="750" y="392" width="30" height="36" fill="#0E0D0C"/><path d="M764 388 L782 372 M770 410 L796 410 M764 432 L782 448" fill="none" stroke="#F87171" stroke-width="6" stroke-linecap="round"/></g>
  <path id="j1" d="M762 404 C800 380 830 350 850 300" fill="none"/><path id="j2" d="M764 410 C810 410 850 420 880 440" fill="none"/><path id="j3" d="M762 416 C800 450 820 500 836 560" fill="none"/>
  <g id="t-f"><text x="220" y="752" text-anchor="middle" class="hl">Fusiform</text><text x="220" y="788" text-anchor="middle" class="s">diffuse: degenerative</text></g>
  <g id="t-s"><text x="590" y="752" text-anchor="middle" class="hl">Saccular</text><text x="590" y="788" text-anchor="middle" class="s">focal: infection, Behçet</text></g>
  <g id="l-rup"><text class="big bad" x="660" y="262">Rupture</text></g>
""")

save(193, "Inflammatory aneurysms", "39.3", [
 Q("The question. Which statement is true of the other forms of aneurysmal disease?",
   "Which is **true** for other forms of **aneurysmal disease**?"),
 A("The correct answer is {reveal}D: the leading cause of death in Behcet disease is aneurysm rupture. {state}In Behcet disease, a ruptured aneurysm is what kills.",
   ["Syphilitic aortitis is due to chronic inflammation of the adventitia", "Takayasu arteritis primarily results in subclavian aneurysms",
    "Mycotic aneurysms are typically diffuse and fusiform", "The leading cause of death in Behcet disease is aneurysm rupture",
    "Giant cell arteritis is not associated with thoracic aneurysms"], 3,
   "In Behçet disease the leading cause of death is **rupture of an aneurysm**."),
 DIV,
 D("Two shapes of aneurysm",
   "Aneurysms come in two shapes. {fus}Fusiform: the whole circumference dilates, as in degenerative disease. {inf}Saccular: inflammation or infection eats through one spot of the wall, {sac}and a pouch blows out, as in infection and in Behcet disease. {rup}It ruptures readily.",
   svg,
   [to("#fl", "fus", attr={"d": FL1}, dur=1.4, note="Fusiform: the whole circumference dilates."), to("#fr", attr={"d": FR1}, dur=1.4), to("#fu", attr={"d": FU1}, dur=1.4),
    show("#t-f", at=0.6),
    show("#infl circle", "inf", pop=True, stagger=0.12, note="Inflammation or infection destroys one spot of the wall."),
    to("#infl", scale=1.25, transformOrigin="50% 50%", dur=0.4, repeat=5, yoyo=True, at=0.4),
    to("#sw", "sac", attr={"d": SW1}, dur=1.5, ease="power2.out", note="Saccular: a focal pouch blows out."), to("#sl", attr={"d": SL1}, dur=1.5, ease="power2.out"),
    hide("#infl", dur=0.5), show("#t-s", at=0.7),
    show("#burst", "rup", dur=0.2, note="It ruptures readily: the leading cause of death in Behçet disease."),
    flow("#j1", count=5, dur=1.0), flow("#j2", count=5, dur=1.0), flow("#j3", count=5, dur=1.0), show("#l-rup", pop=True, at=0.2)]),
 F("A saccular aneurysm", "{sac}Here is one on CT: a saccular, infected aneurysm of the aortic arch.",
   "lib:images/rutherford-vascular/fig-78.1.jpg", "Rutherford's Vascular Surgery, Fig. 78.1",
   [M("ring", "sac", x=0.5, y=0.37, r=0.15, label="Saccular mycotic aneurysm", tone="bad", side="bottom")]),
 TB("Which disease does what",
    "{b}Behcet disease: aneurysms that rupture. {s}Syphilis destroys the media of the ascending aorta. {t}Takayasu mostly narrows and blocks. {m}Mycotic aneurysms are saccular and focal. {g}Giant cell arteritis does cause thoracic aneurysms.",
    ["Disease", "What it does"],
    [ROW(["Behçet", "Aneurysms that rupture: the leading cause of death"], "b", True), ROW(["Syphilis", "Destroys the media of the ascending aorta"], "s"),
     ROW(["Takayasu", "Stenosis and occlusion more than aneurysm"], "t"), ROW(["Mycotic", "Saccular and focal, not fusiform"], "m"),
     ROW(["Giant cell arteritis", "Thoracic aortic aneurysm, years later"], "g")]),
 R("Take home. {a}Saccular aneurysms come from a wall destroyed at one spot. {answer}In Behcet disease, aneurysm rupture is the leading cause of death.",
   [("a", "**Saccular** aneurysm: a wall destroyed at one spot")],
   "D · In Behçet disease, **aneurysm rupture** is the leading cause of death"),
])
