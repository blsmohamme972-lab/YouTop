from sb import *
from parts import *

bean = lambda i, y: f'<path id="k{i}" class="neutral" d="M850 {y} C900 {y} 920 {y + 50} 900 {y + 96} C884 {y + 130} 840 {y + 130} 836 {y + 100} C834 {y + 84} 860 {y + 80} 860 {y + 62} C860 {y + 44} 830 {y + 40} 834 {y + 20} C836 {y + 6} 842 {y} 850 {y} Z"/>'
svg = SVG("60 30 900 900", f"""
  {heart4(lvad=True)}
  <path id="regpath" fill="none" stroke="none" d="M410 84 C440 130 452 190 456 232 L478 430 L600 560"/>
  <g id="l-ai"><circle class="dot" cx="456" cy="236" r="6"/><path class="lead" d="M456 236 L764 172"/><text class="bad" x="772" y="166">leaking</text><text class="bad" x="772" y="204">aortic valve</text></g>
  <g id="l-fix"><circle class="dot" cx="456" cy="236" r="6"/><path class="lead" d="M456 236 L764 172"/><text class="good" x="772" y="166">repaired</text><text class="good" x="772" y="204">or replaced</text></g>
  {bean(1, 330)}{bean(2, 500)}
  <text id="l-k0" class="s" x="872" y="310" text-anchor="middle">kidneys</text>
  <g id="kx"><path class="line" style="stroke:#25282D; stroke-width:9" d="M836 440 L906 510 M906 440 L836 510"/></g>
  <g id="l-k"><text class="bad" x="940" y="700" text-anchor="end">Dialysis-</text><text class="bad" x="940" y="738" text-anchor="end">dependent:</text><text class="bad" x="940" y="776" text-anchor="end">no device</text></g>
""")

save(252, "Mechanical circulatory support", "51.2", [
 Q("The question. Which of the following is a contraindication to mechanical circulatory support?",
   "Which of the following is a **contraindication** to **mechanical circulatory support**?"),
 A("The correct answer is {reveal}B: dialysis-dependent renal failure. {state}Irreversible failure of another organ means the patient is unlikely to benefit from a pump.",
   ["Need for both right and left heart support", "Dialysis-dependent renal failure", "Moderate aortic insufficiency", "Atrial fibrillation", "Patent foramen ovale"], 1,
   "**Dialysis-dependent renal failure**, irreversible organ failure, contraindicates a device."),
 DIV,
 D("What a pump can work around",
   "{p}The pump takes blood from the left ventricle and returns it to the aorta. {ai}If the aortic valve leaks, that blood falls straight back into the ventricle and circles through the pump. {fix}So the valve is repaired or replaced at the same operation. {k}But no pump gives back kidneys that are already lost.",
   svg,
   [flow("#lvadpath", "p", until="fix", count=6, dur=2.6, color="#D9584A", r=10, note="Left ventricle, pump, ascending aorta."),
    flow("#regpath", "ai", until="fix", count=4, dur=1.2, color="#E8472A", r=10), show("#l-ai", note="Aortic insufficiency: a closed loop, and no forward flow."),
    hide("#l-ai", "fix", dur=0.3), show("#l-fix", note="Fixed at the same operation: all the flow goes forward."), to("#av path", stroke="#2E7D66", dur=0.4), flow("#lvadpath", count=6, dur=2.6, color="#D9584A", r=10, until="k"),
    hide("#l-fix", "k", dur=0.3), to("#k1, #k2", fill="#E8472A", stroke="#8E2B1A", dur=0.6, note="Irreversible end-organ failure: the patient will not benefit."), show("#kx", at=0.8, pop=True), show("#l-k", at=1.0)]),
 TB("Fix it, or stop",
    "{a}Both ventricles failing: biventricular support. {b}A patent foramen ovale is closed, or unloading the left side opens a right-to-left shunt. {c}Atrial fibrillation is tolerated.",
    ["Finding", "Answer"],
    [ROW(["Needs right and left support", "Biventricular devices"], "a"), ROW(["Moderate aortic insufficiency", "Repair or replace the valve"]),
     ROW(["Patent foramen ovale", "Close it: right-to-left shunt otherwise"], "b"), ROW(["Atrial fibrillation", "Tolerated"], "c"),
     ROW(["Dialysis-dependent renal failure", "{-Contraindication-}"], None, True)]),
 R("Take home. {a}Cardiac problems are fixed at the implant; lost organs are not. {answer}Dialysis-dependent renal failure contraindicates mechanical support.",
   [("a", "Valve, shunt, right ventricle: **fixed at the implant**")],
   "B · **Dialysis-dependent renal failure**"),
])
