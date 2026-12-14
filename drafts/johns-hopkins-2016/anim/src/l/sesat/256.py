from sb import *
from atlas import *
from propk import *
import math

BL = "#5B6EBA"
fp = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
AIR = "M426 20 L426 372 C426 400 410 428 380 452 L262 546 L294 588 L414 494 C440 474 458 462 470 462 C482 462 500 474 526 494 L646 588 L678 546 L560 452 C530 428 514 400 514 372 L514 20 Z"
AIR2 = "M426 20 L426 300 C470 350 440 424 392 448 L270 540 L290 572 L414 494 C440 474 458 462 470 462 C482 462 500 474 526 494 L646 588 L678 546 L560 452 C530 428 500 400 498 340 L514 20 Z"
rings = "".join(f'<path d="M434 {y} L506 {y}" stroke="#A8935F" stroke-width="4" opacity=".7"/>' for y in range(50, 290, 34))
TRUNK = "M470 800 C470 730 450 670 404 624 C350 590 270 566 130 552"
d1 = SVG("40 0 920 800",
         tube("M522 20 L522 800", 70, "mus", "oes") + tube("M330 578 C296 470 380 384 470 384 C580 384 690 440 820 500", 46, "ven", "lpa-s")
         + cel(AIR, "tissue", "air") + rings
         + tube("M440 646 C520 590 640 590 820 548", 46, "ven", "lpa-n") + tube(TRUNK, 60, "ven", "mpa")
         + '<circle id="pin" cx="452" cy="396" r="64" fill="none" stroke="#C0392B" stroke-width="8" opacity="0"/>'
         + fp("f-n", "M470 790 C470 730 450 670 440 646 C520 590 640 590 820 548")
         + fp("f-s", "M470 790 C470 730 450 670 404 624 C370 600 340 590 330 578 C296 470 380 384 470 384 C580 384 690 440 820 500") + fp("f-r", TRUNK)
         + lab("l-t", 110, 120, ["trachea"], (438, 132), frm=(250, 108)) + lab("l-o", 640, 120, ["oesophagus"], (548, 132))
         + lab("l-r", 60, 700, ["right pulmonary", "artery"], (230, 560), frm=(170, 668))
         + lab("l-l", 640, 660, ["left pulmonary", "artery"], (720, 570), frm=(740, 628)) + lab("l-s", 640, 660, ["left pulmonary", "artery"], (720, 458), frm=(740, 628))
         + txt(575, 776, "pulmonary trunk", anchor="start"))
cx, cy = 280, 330
def ends(r, a):
    s, c = math.sin(math.radians(a)), math.cos(math.radians(a)); return cx - r * s, cy + r * c, cx + r * s, cy + r * c
def arc(r, a):
    x1, y1, x2, y2 = ends(r, a); return f"M{x1:.1f} {y1:.1f} A{r} {r} 0 1 1 {x2:.1f} {y2:.1f}"
def memb(r, a):
    x1, y1, x2, y2 = ends(r, a); return f"M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}"
T1 = "M700 120 L700 260 L700 500 C700 548 682 584 640 616 L664 650 L722 606 C740 592 760 592 778 606 L836 650 L860 616 C818 584 800 548 800 500 L800 260 L800 120 Z"
T2 = "M700 120 L700 260 L730 500 C730 548 700 584 640 616 L664 650 L734 606 C742 598 758 598 766 606 L836 650 L860 616 C800 584 770 548 770 500 L800 260 L800 120 Z"
marks = "".join(f'<path d="M734 {y} L766 {y}" stroke="#A8935F" stroke-width="4" opacity=".7"/>' for y in range(150, 500, 38))
d2 = SVG("40 0 920 800",
         f'<circle cx="{cx}" cy="{cy}" r="200" fill="#F1CEC6" stroke="#96584E" stroke-width="5"/><circle id="lum" cx="{cx}" cy="{cy}" r="120" fill="#5A2F2A"/>'
         f'<path id="memb" d="{memb(150, 42)}" fill="none" stroke="#D88A7C" stroke-width="18" stroke-linecap="round"/>'
         f'<g id="cart"><path d="{arc(150, 42)}" fill="none" stroke="#A39679" stroke-width="38" stroke-linecap="round"/><path d="{arc(150, 42)}" fill="none" stroke="#FBF6EA" stroke-width="30" stroke-linecap="round"/></g>'
         + txt(cx, 90, "through the bronchoscope") + '<g id="t-c">' + txt(cx, 590, "normal: C-shaped rings") + '</g><g id="t-o" opacity="0">' + txt(cx, 590, "complete rings: an O") + '</g>'
         + cel(T1, "tissue", "tsil") + marks + txt(750, 90, "the trachea")
         + '<g id="rowa">' + txt(500, 716, "normal airway: re-implant the artery alone") + '</g><g id="rowb">' + txt(500, 768, "complete rings: repair the trachea as well") + '</g>')

save(256, "A pulmonary artery sling", "256", [
 Q("The question. A newborn has respiratory distress. Echo shows the left pulmonary artery arising from the right pulmonary artery. The best next step?",
   "Full-term newborn, respiratory distress, normal chest film. Echo: small ASD and a **left pulmonary artery arising from the right pulmonary artery**.", ask="The best next step?"),
 A("The answer is {reveal}A. {state}Bronchoscopy, to look at the airway first.",
   ["Bronchoscopy", "Cardiac catheterization", "Cardiac MRI", "Pulmonary artery sling repair"], 0,
   "**Bronchoscopy**: the airway first."),
 DIV,
 D("A sling round the trachea",
   "{n}The left pulmonary artery should leave the trunk and pass in front of the airway. {s}In a sling it arises from the right pulmonary artery, {b}and hooks back between the trachea and the oesophagus, {c}squeezing the lower trachea and the right bronchus.",
   d1,
   [flow("#f-r", color=BL, r=6, count=2, dur=2.4), flow("#f-n", color=BL, r=6, count=2, dur=2.4, until="s"),
    pulse("#lpa-n", "n", times=2, note="Normal: it passes in front of the airway."),
    to("#lpa-n", "s", opacity=0, dur=.8), hide("#l-l", "s"), show("#lpa-s", "s", at=.5), show("#l-s", "s", at=.9),
    flow("#f-s", "s", color=BL, r=6, count=3, dur=3.0, at=.9, note="Sling: it arises from the right artery,"),
    pulse("#lpa-s", "b", times=2, note="and hooks between trachea and oesophagus."),
    to("#air path", "c", attr={"d": AIR2}, dur=1.2), to("#pin", "c", opacity=1, dur=.5, at=.6), pulse("#pin", "c", times=2, at=1.1, note="It squeezes the trachea and right bronchus.")]),
 D("The airway decides the operation",
   "{h}About half of these infants also have complete cartilage rings: {o}a closed O instead of a C, with a long narrow trachea. {y}So look first. A normal airway needs only the artery re-implanted; {z}complete rings are repaired at the same operation.",
   d2,
   [pulse("#cart", "h", times=2, note="About half also have complete rings."),
    to("#cart path", "o", attr={"d": arc(96, 2)}, dur=1.4), to("#memb", "o", attr={"d": memb(96, 2)}, dur=1.4), to("#lum", "o", attr={"r": 62}, dur=1.4),
    to("#t-c", "o", opacity=0, dur=.4), to("#t-o", "o", opacity=1, dur=.4, at=.5),
    to("#tsil path", "o", attr={"d": T2}, dur=1.6, at=.4, note="A closed O, and a long narrow trachea."),
    show("#rowa", "y", note="So look first, with a bronchoscope."), show("#rowb", "z", note="The airway decides the operation.")]),
 WN("{b}Catheterization and {c}MRI add little to the echo. {d}Repairing the sling blind could leave a fixed tracheal stenosis.",
    [W("b", 1, "Adds **little** to the echo."), W("c", 2, "Adds **little** to the echo."), W("d", 3, "Could leave a **fixed tracheal stenosis**.")]),
 R("Take home. {a}A pulmonary artery sling compresses the airway from behind. {b}Half have complete tracheal rings. {answer}Bronchoscopy first.",
   [("a", "The sling compresses the airway **from behind**"), ("b", "Half have **complete tracheal rings**")],
   "**Bronchoscopy** first"),
])
