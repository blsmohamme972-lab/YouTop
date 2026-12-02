from sb import *

def wall(side, bulge):
    if side == "L":
        return f"M372 770 C340 730 340 680 372 650 C{372-bulge} 560 {372-bulge} 420 372 330"
    return f"M528 770 C560 730 560 680 528 650 C{528+bulge} 560 {528+bulge} 420 528 330"
def lumen(b):
    return f"M372 770 C340 730 340 680 372 650 C{372-b} 560 {372-b} 420 372 330 L528 330 C{528+b} 420 {528+b} 560 528 650 C560 680 560 730 528 770 Z"
cells = "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="#7DD3FC"/>' for x, y in [(380, 96), (410, 84), (440, 100), (470, 86), (500, 98), (525, 86), (425, 112), (485, 114)])

svg = SVG("40 30 820 850", f"""
  <rect class="panel" x="310" y="52" width="280" height="86" rx="20"/>
  <text class="mono" x="450" y="40" text-anchor="middle" style="fill:#7DD3FC">NEURAL CREST CELLS</text>
  {cells}
  <!-- left ventricular outflow -->
  <path class="muscle" d="M330 770 L372 770 L390 850 L330 850 Z"/><path class="muscle" d="M570 770 L528 770 L510 850 L570 850 Z"/>
  <path d="M374 772 L526 772 L508 850 L392 850 Z" fill="#2B0E11"/>
  <text class="mono" x="450" y="836" text-anchor="middle">LV</text>
  <!-- root and ascending aorta, cut lengthwise -->
  <path id="lum" d="{lumen(0)}" fill="#5E1418"/>
  <path id="wl" class="w" d="{wall('L', 0)}" fill="none" stroke="#C98A8A" stroke-width="26" stroke-linecap="round"/>
  <path id="wr" class="w" d="{wall('R', 0)}" fill="none" stroke="#C98A8A" stroke-width="26" stroke-linecap="round"/>
  <text class="mono" x="652" y="340">ASCENDING</text><text class="mono" x="652" y="374">AORTA</text>
  <g id="cusps"><path class="w" d="M378 764 C402 742 430 716 450 708" fill="none" stroke="#F3E3C3" stroke-width="10" stroke-linecap="round"/><path class="w" d="M522 764 C498 742 470 716 450 708" fill="none" stroke="#F3E3C3" stroke-width="10" stroke-linecap="round"/></g>
  <g id="prosth"><rect class="metal" x="366" y="752" width="34" height="20" rx="5"/><rect class="metal" x="500" y="752" width="34" height="20" rx="5"/><path d="M404 760 L446 742 M496 760 L454 742" fill="none" stroke="#EEF2F6" stroke-width="7" stroke-linecap="round"/></g>
  <path id="p1" d="M400 130 C250 200 240 380 330 470 C345 484 356 492 368 498" fill="none"/>
  <path id="p2" d="M450 138 C452 300 448 520 450 700" fill="none"/>
  <!-- the valve seen from above -->
  <g id="bav"><circle cx="716" cy="700" r="62" fill="#F1DFC0" stroke="#C98A8A" stroke-width="8"/><path d="M664 706 C700 684 736 684 768 706" fill="none" stroke="#5A2A33" stroke-width="6" stroke-linecap="round"/><path d="M716 690 L716 640" fill="none" stroke="#B08968" stroke-width="5" stroke-linecap="round" stroke-dasharray="3 9"/>
    <text class="hl" x="716" y="806" text-anchor="middle">Bicuspid valve</text></g>
  <g id="l-media"><text class="sky" x="300" y="520" text-anchor="end">Aortic</text><text class="sky" x="300" y="556" text-anchor="end">media</text><path class="lead sky" d="M308 530 L356 520"/></g>
  <g id="l-cusp"><text class="sky" x="300" y="700" text-anchor="end">Valve</text><text class="sky" x="300" y="736" text-anchor="end">cusps</text><path class="lead sky" d="M308 716 L400 744"/></g>
  <g id="l-dil"><text class="bad" x="652" y="480">Wall dilates</text></g>
  <g id="l-avr"><text x="300" y="806" text-anchor="end">New valve</text><path class="lead" d="M308 798 L364 770"/></g>
  <g id="l-still"><text class="bad" x="652" y="480">Still dilating</text></g>
""")

save(192, "Bicuspid aortic valve", "39.2", [
 Q("The question. Which statement is true of the aorta in bicuspid aortic valve disease?",
   "Which is **true** regarding histopathology of the aorta in association with a **bicuspid aortic valve**?"),
 A("The correct answer is {reveal}C: the valve cusps and the media of the ascending aorta arise from the same neural crest cells. {state}Valve and aorta share one origin.",
   ["Twenty percent of patients have a first-degree relative with a bicuspid valve", "There is a five-fold incidence of ascending aortic dilation",
    "The valve cusps and ascending arterial media arise from the same neural crest cells", "Apoptosis occurs in the valve leaflets",
    "Fibrillin-1 deficiency is not associated with bicuspid valve"], 2,
   "The valve cusps and the ascending aortic media arise from the same **neural crest cells**."),
 DIV,
 D("One origin, two lesions",
   "{crest}In the embryo, neural crest cells migrate to the outflow of the heart. {same}They build both the aortic valve cusps and the media of the ascending aorta. {bav}One fault, two lesions: a bicuspid valve, {dil}and a wall that dilates. {avr}Replace the valve, and the aorta can still dilate.",
   svg,
   [flow("#p1", "crest", until="bav", count=5, dur=2.0, color="#7DD3FC", r=8, note="Neural crest cells migrate to the heart's outflow."),
    flow("#p2", until="bav", count=5, dur=2.0, color="#7DD3FC", r=8),
    to(".w", "same", stroke="#7DD3FC", dur=0.8, note="They form the valve cusps and the aortic media: one origin."),
    show("#l-media, #l-cusp", at=0.3),
    show("#bav", "bav", pop=True, note="One developmental fault, two lesions: a bicuspid valve..."),
    to("#wl", "dil", attr={"d": wall("L", 70)}, stroke="#F87171", dur=1.6, note="...and a weak media: the ascending aorta dilates."),
    to("#wr", attr={"d": wall("R", 70)}, stroke="#F87171", dur=1.6), to("#lum", attr={"d": lumen(70)}, dur=1.6),
    hide("#l-media", dur=0.3), show("#l-dil", at=0.8),
    hide("#cusps, #l-cusp, #l-dil, #bav", "avr", dur=0.4), show("#prosth", at=0.3, pop=True), show("#l-avr", at=0.4),
    to("#wl", attr={"d": wall("L", 105)}, dur=1.8, at=1.0, note="A new valve does not cure the wall: the aorta is watched for life."),
    to("#wr", attr={"d": wall("R", 105)}, dur=1.8, at=1.0), to("#lum", attr={"d": lumen(105)}, dur=1.8, at=1.0),
    show("#l-still", at=1.4)]),
 F("At operation", "{an}At operation: an aneurysm of the ascending aorta, above a bicuspid valve.",
   "lib:images/endovascular-aortic-repair/fig-2.33.jpg", "Endovascular Aortic Repair, Fig. 2.33",
   [M("ring", "an", x=0.43, y=0.5, r=0.3, label="Ascending aortic aneurysm", tone="bad", side="bottom")]),
 WN("{a}About one relative in ten is affected, not one in five. {d}Apoptosis is in the aortic media, not the leaflets. {e}And fibrillin-1 is reduced in these aortas.",
   [W("a", 0, "About 1 in 10 first-degree relatives"), W("d", 3, "Apoptosis is in the aortic media, not the leaflets"),
    W("e", 4, "Fibrillin-1 is reduced in the bicuspid aorta")]),
 R("Take home. {a}After replacing a bicuspid valve, keep watching the aorta. {answer}Cusps and aortic media arise from the same neural crest cells.",
   [("a", "After replacing a bicuspid valve, **keep watching the aorta**")],
   "C · Cusps and aortic media: the same **neural crest cells**"),
])
