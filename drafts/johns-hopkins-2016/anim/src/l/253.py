from sb import *
from parts import *

svg = SVG("60 30 800 1000", f"""
  {heart4(lvad=True)}
  <path id="line" class="ln-neutral" style="stroke:#3A3D42" stroke-width="9" stroke-linecap="round" d="M572 860 C660 880 700 930 690 990"/>
  <path id="skin" class="guide" d="M560 960 L840 960"/>
  <g id="l-in"><circle class="dot" cx="552" cy="776" r="6"/><path class="lead" d="M552 776 L690 760"/><text x="698" y="756">Inflow:</text><text x="698" y="794">LV apex</text></g>
  <g id="l-out"><circle class="dot" cx="250" cy="170" r="6"/><path class="lead" d="M250 170 L200 116"/><text x="76" y="62">Outflow:</text><text x="76" y="100">ascending aorta</text></g>
  <g id="l-pump"><circle class="dot" cx="470" cy="880" r="6"/><path class="lead" d="M470 880 L330 930"/><text x="322" y="930" text-anchor="end">Pump: in the</text><text x="322" y="968" text-anchor="end">pericardium</text></g>
  <g id="l-dl"><text class="s" x="840" y="944" text-anchor="end">skin</text><text x="560" y="1010" text-anchor="end">Driveline, tunnelled out</text></g>
""")

save(253, "Ventricular assist devices", "51.3", [
 Q("The question. Which statement is true of permanent mechanical circulatory devices?",
   "Which of the following is **true** regarding **permanent** mechanical circulatory devices?"),
 A("The correct answer is {reveal}A: device placement is usually performed on cardiopulmonary bypass. {state}The ventricle is opened at its apex, so the heart is supported on bypass while the pump goes in.",
   ["Device placement usually is performed on cardiopulmonary bypass", "Inflow in the right superior pulmonary vein, outflow in the aortic arch",
    "Postoperative anticoagulation with Coumadin is optional for most devices", "The device is positioned within the peritoneum",
    "The drive line should be tunneled out through the left lower quadrant"], 0,
   "Permanent assist devices are usually implanted **on cardiopulmonary bypass**."),
 DIV,
 D("Where each part goes",
   "{in}The inflow cannula is cored into the apex of the left ventricle. {pump}The pump sits in the pericardium, or in a pocket in front of the peritoneum, never inside it. {out}The outflow graft is sewn to the ascending aorta. {flow}Blood now bypasses the failing ventricle. {dl}The driveline is tunnelled out through the abdominal wall.",
   svg,
   [show("#inflow", "in", pop=True, note="Inflow: the left ventricular apex, not a pulmonary vein."), show("#l-in"),
    show("#pump", "pump", pop=True, note="The pump: pericardial or preperitoneal, never intraperitoneal."), show("#l-pump"), hide("#l-in", dur=0.3),
    drw("#graft", "out", dur=1.4, note="Outflow: the ascending aorta, not the arch."), show("#l-out", at=1.0), hide("#l-pump", dur=0.3),
    flow("#lvadpath", "flow", count=7, dur=2.6, color="#D9584A", r=10), hide("#l-out", dur=0.3),
    drw("#line", "dl", dur=1.0, note="The driveline carries power and control through the skin."), show("#skin"), show("#l-dl", at=0.5)],
   hidden=["#inflow", "#pump"]),
 WN("{c}Warfarin is required, usually with aspirin, to keep the pump free of clot. {b}{d}{e}The other options put the cannulas, the pump or the driveline in the wrong place.",
    [W("c", 2, "Warfarin is required, usually with aspirin"), W("b", 1, "Inflow is the LV apex; outflow the ascending aorta"),
     W("d", 3, "Pericardium or preperitoneal pocket"), W("e", 4, "Tunnelled through the upper abdominal wall")]),
 R("Take home. {a}Apex in, ascending aorta out, warfarin always. {answer}And the implantation is usually done on cardiopulmonary bypass.",
   [("a", "**Apex** in, **ascending aorta** out, **warfarin** always")],
   "A · Implanted **on cardiopulmonary bypass**"),
])
