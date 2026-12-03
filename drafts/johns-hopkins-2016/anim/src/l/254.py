from sb import *

A0, P0 = "M300 355 L456 386", "M600 355 L444 386"           # leaflets closed
A1, P1 = "M300 355 L370 486", "M600 355 L548 470"           # open
CA0, CP0 = "M456 386 L360 640", "M444 386 L540 640"
CA1, CP1 = "M370 486 L360 640", "M548 470 L540 640"
svg = SVG("0 0 900 900", f"""
  <path class="muscle" d="M210 100 C210 20 690 20 690 100 L720 420 C720 640 560 820 450 866 C340 820 180 640 180 420 Z"/>
  <path class="cavity" d="M262 112 C262 70 638 70 638 112 L650 330 L250 330 Z"/>
  <path class="cavity" d="M250 380 L650 380 C650 600 540 740 450 792 C360 740 250 600 250 380 Z"/>
  <path class="cavity" d="M300 328 L600 328 L600 382 L300 382 Z"/>
  <path class="muscle-dark" d="M336 700 L352 620 L378 624 L384 720 Z"/><path class="muscle-dark" d="M564 700 L548 620 L522 624 L516 720 Z"/>
  <path id="ca" class="chord" d="{CA0}"/><path id="cp" class="chord" d="{CP0}"/>
  <path id="al" class="leaflet" d="{A0}"/><path id="pl" class="leaflet" d="{P0}"/>
  <text class="mono" x="450" y="150" text-anchor="middle">LEFT ATRIUM</text>
  <text class="mono" x="450" y="610" text-anchor="middle">LV</text>
  <path id="fill" fill="none" stroke="none" d="M450 190 L450 560"/>
  <path id="jet" fill="none" stroke="none" d="M450 372 L450 190"/>
  <g id="l-al"><circle class="dot" cx="340" cy="400" r="6"/><path class="lead" d="M340 400 L150 470"/><text x="20" y="500">anterior</text><text x="20" y="538">leaflet</text></g>
  <g id="l-pl"><circle class="dot" cx="566" cy="420" r="6"/><path class="lead" d="M566 420 L760 470"/><text x="880" y="500" text-anchor="end">posterior</text><text x="880" y="538" text-anchor="end">leaflet</text></g>
  <text id="l-jet" class="bad" x="450" y="250" text-anchor="middle">regurgitant jet</text>
""")

save(254, "LVAD implantation", "51.4", [
 Q("The question. During L V A D implantation, which echocardiographic plane is best for assessing the mitral valve?",
   "During **LVAD implantation**, which echocardiographic plane is best for assessing the **mitral valve**?"),
 A("The correct answer is {reveal}D: the vertical long axis. {state}It cuts through the atrium, the valve and the ventricle, and shows both leaflets along their whole length.",
   ["Axial", "Coronal", "Double-oblique", "Vertical long axis", "Short axis"], 3,
   "The **vertical long axis** shows both mitral leaflets along their length."),
 DIV,
 D("The valve seen from the side",
   "{v}This is the vertical long axis: left atrium above, left ventricle below, the mitral valve between them. {o}In diastole both leaflets swing open, and their motion can be judged from hinge to tip. {c}In systole they meet. {j}Prolapse, tethering, or a jet of regurgitation shows at once.",
   svg,
   [pulse("#al, #pl", "v", times=1, scale=1.0, note="One cut through atrium, valve and ventricle."),
    to("#al", "o", attr={"d": A1}, dur=0.7), to("#pl", attr={"d": P1}, dur=0.7), to("#ca", attr={"d": CA1}, dur=0.7), to("#cp", attr={"d": CP1}, dur=0.7),
    flow("#fill", until="c", count=5, dur=1.3, color="#D9584A", r=11), show("#l-al", at=0.5, note="Diastole: how far, and how freely, each leaflet opens."), show("#l-pl", at=0.5),
    to("#al", "c", attr={"d": A0}, dur=0.5, note="Systole: where the leaflets meet."), to("#pl", attr={"d": P0}, dur=0.5), to("#ca", attr={"d": CA0}, dur=0.5), to("#cp", attr={"d": CP0}, dur=0.5),
    hide("#l-al", dur=0.3), hide("#l-pl", dur=0.3),
    to("#pl", "j", attr={"d": "M600 355 L470 330"}, stroke="#E8472A", dur=0.6, note="A leaflet that prolapses, and the jet behind it."), to("#cp", attr={"d": "M470 330 L540 640"}, dur=0.6),
    flow("#jet", at=0.5, count=5, dur=0.8, color="#E8472A", r=10), show("#l-jet", at=0.7)]),
 P("Why the mitral valve matters here",
   "{a}Significant mitral stenosis starves the pump of inflow, so it is corrected before the pump starts. {b}Functional regurgitation usually improves, once the ventricle is unloaded. {c}A short axis view cuts across the valve, and shows its opening, not the length of its leaflets.",
   [I("a", "**Mitral stenosis**: correct it before the pump starts", icon="alert", tone="bad"), I("b", "**Functional regurgitation**: usually improves with unloading", icon="check", tone="good"),
    I("c", "Short axis: the orifice, not the leaflets' length")]),
 R("Take home. {a}Look at the leaflets along their length. {answer}The vertical long axis is the best plane for the mitral valve.",
   [("a", "Both leaflets, **hinge to tip**, in one view")],
   "D · **Vertical long axis**"),
])
