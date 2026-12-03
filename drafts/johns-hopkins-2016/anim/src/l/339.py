from sb import *
from atlas import *

h = heart("dorv").replace(RV_DORV, RV_DORV_F)
svg = SVG("-110 40 1030 950", f"""
  {DEFS}{h}
  <g id="pinch"><path class="accent" d="M446 446 L468 438 L462 462 Z"/><path class="accent" d="M510 452 L488 444 L494 468 Z"/></g>
  <g id="tunnel"><path d="M398 432 L448 428 C452 470 470 500 462 566 C438 570 418 540 408 508 C400 480 398 456 398 432 Z" fill="#FBF9F4" fill-opacity=".82" stroke="#6F6A60" stroke-width="3"/>
    <path d="M404 440 C404 480 416 536 440 560" {STITCH}/></g>
  <path id="fl" fill="none" stroke="none" d="M620 720 C580 620 540 560 500 530 C450 520 430 480 424 430 C430 330 440 220 560 172 C660 150 730 240 742 380"/>
  <path id="fp" fill="none" stroke="none" d="M380 740 C400 640 470 500 478 404 C486 350 520 308 566 270 L780 248"/>
  <g id="l-t"><path class="lead" d="M404 500 L60 500"/><circle class="dot" cx="60" cy="500" r="5"/><text class="s" x="48" y="462" text-anchor="end">tunnel patch:</text><text class="s" x="48" y="494" text-anchor="end">left ventricle</text><text class="s" x="48" y="526" text-anchor="end">to the aorta</text></g>
  <g id="l-r"><text class="s" x="-96" y="320">outflow to the</text><text class="s" x="-96" y="352">lungs relieved</text></g>
  <g id="l-y"><text class="good big" x="-96" y="860">Within the first year</text><text class="s" x="-96" y="900">complete repair, no palliation first</text></g>
""")

save(339, "Double outlet right ventricle", "71.4", [
 Q("The question. Which is correct regarding surgical repair of double outlet right ventricle?",
   "Which is correct regarding **surgical repair of DORV**?"),
 A("The correct answer is {reveal}B. {state}Most centres repair a subaortic defect with outflow obstruction completely within the first year of life.",
   ["Tunnel repair after 1 year of palliation for subaortic or doubly committed VSD, no RVOTO", "Most centers repair subaortic VSD with RVOTO completely within the first year of life",
    "The operation of choice for subpulmonary VSD without RVOTO is the atrial switch operation", "Arch hypoplasia with Taussig-Bing heart is best treated with a two-stage repair", "Noncommitted VSD is treated with simple patch closure of the VSD"], 1,
   "Subaortic VSD with RVOTO: **complete repair in the first year**."),
 DIV,
 D("A tunnel to the aorta",
   "{t}A patch tunnels the left ventricle, through the defect, to the aorta. {r}The narrowed outflow to the lungs is relieved, as in tetralogy. {y}Most centres do all of this within the first year of life, and palliation first is seldom needed.",
   svg,
   [show("#tunnel", "t", dur=0.9, note="Intraventricular tunnel: LV through the VSD to the aorta."), show("#l-t", at=0.4), flow("#fl", at=1.0, until="y", count=5, dur=2.6, color="#F08A7B", r=9),
    hide("#pinch", "r", dur=0.4, note="The right ventricular outflow obstruction is relieved."), to("#rv", attr={"d": RV_DORV}, dur=1.2), flow("#fp", at=0.8, until="y", count=5, dur=2.4, color="#FBF9F4", r=8), show("#l-r", at=0.6),
    show("#l-y", "y", note="Complete repair within the first year of life.")],
   hidden=["#tunnel", "#l-t", "#l-r", "#l-y"]),
 WN("{a}There is no year of palliation first. {c}A subpulmonary defect, the Taussig Bing heart, needs an arterial switch, not an atrial one. {d}With arch hypoplasia it is still done in one stage. {e}And a noncommitted defect needs a complex tunnel, or a single ventricle route.",
    [W("a", 0, "Palliation first is **seldom needed**"), W("c", 2, "Taussig-Bing: **arterial switch** + VSD closure"), W("d", 3, "Arch repair in the **same stage**"), W("e", 4, "Noncommitted VSD: **not** a simple patch")]),
 R("Take home. {a}Tunnel the left ventricle to the aorta, open the way to the lungs. {answer}Complete repair within the first year of life.",
   [("a", "Tunnel patch + **outflow relief**, as in tetralogy")],
   "B · **Complete repair in the first year**"),
])
