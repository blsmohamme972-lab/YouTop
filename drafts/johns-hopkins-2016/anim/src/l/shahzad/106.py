from sb import *
from parts import *
from atlas import lab, gauge, gset

GY, GH = 420, 300
svg = SVG("-200 30 1180 960", f"""
  {heart4(lvad=True)}
  <path id="pul" fill="none" stroke="none" d="M330 600 C360 480 420 300 520 210 C560 150 620 120 660 100"/>
  <path id="pav" d="M520 210 C540 150 600 110 660 100" fill="none" stroke="#3F4D94" stroke-width="44" opacity="0"/>
  {gauge("ra", -180, GY, 80, GH, "#3F4D94", "RAP", 0.4)}
  {gauge("la", -80, GY, 80, GH, "#C0392B", "LAP", 0.5)}
  {badge("b-n", -180, 860, "inhaled nitric oxide", "#2F7D5B")}
  {lab("l-l", -195, 110, ["The LVAD can pump", "only what the right", "ventricle sends it"], (520, 846), "", frm=(110, 130))}
  {lab("l-r", -195, 110, ["the right ventricle", "fails: RAP over 20,", "LAP under 15"], (330, 560), "bad", frm=(110, 130))}
  {lab("l-n", -195, 110, ["Open the lung vessels:", "less work for the right", "ventricle"], cls="good")}
""")

save(106, "Right heart failure after LVAD", "106", [
 Q("The question. After an LVAD is placed following a difficult CABG, the cardiac index is under 2, left atrial pressure under 15, and right atrial pressure over 20. What is the next step?",
   "After an **LVAD**: CI < 2, **LAP < 15**, **RAP > 20**. Next step?", facts=["CI < 2", "LAP < 15", "RAP > 20"]),
 A("The correct answer is {reveal}C. {state}Nitric oxide.",
   ["Place an RVAD", "Insert a balloon pump", "Nitric oxide", "Redo the CABG", "More fluid"], 2,
   "Inhaled **nitric oxide**."),
 DIV,
 D("The right side cannot keep up",
   "{l}A left ventricular assist device can only pump what the right ventricle delivers to it, across the lungs. {r}A stunned right ventricle, or one facing a raised lung resistance, may fail once the device runs: the right side is full, and the device is underfilled. {n}The first step is to lower the right ventricle's afterload with a pulmonary vasodilator, inhaled nitric oxide, usually with inotropic support.",
   svg,
   [flow("#lvadpath", "l", until="r", count=6, dur=2.6, color="#C0392B", r=9, note="LVAD output depends on RV output across the lungs."), show("#l-l", at=0.3),
    to("#rv", "r", scale=1.15, svgOrigin="330 560", dur=1.8, note="RV failure: RAP > 20, LAP < 15, low CI."), to("#raf", at=0.3, attr=gset(GY, GH, 0.9), dur=1.8), to("#laf", at=0.3, attr=gset(GY, GH, 0.2), dur=1.8), hide("#l-l", dur=0.2), show("#l-r", at=0.3),
    show("#b-n", "n", pop=True, note="Inhaled NO: selective pulmonary vasodilator; plus inotropes."), to("#pav", at=0.4, opacity=0.5, dur=1.0), flow("#pul", at=0.8, count=6, dur=1.8, color="#3F4D94", r=9), to("#rv", at=0.8, scale=1.0, svgOrigin="330 560", dur=1.8), to("#raf", at=0.8, attr=gset(GY, GH, 0.5), dur=1.8), to("#laf", at=0.8, attr=gset(GY, GH, 0.5), dur=1.8), hide("#l-r", dur=0.2), show("#l-n", at=0.3)],
   hidden=["#b-n", "#l-l", "#l-r", "#l-n"]),
 WN("Why not the others? {a}A right ventricular assist device is placed only if the right side still fails after this. {e}More fluid would overload a failing right ventricle. {b}A balloon pump {d}or a redo do not treat the right side.",
    [W("a", "A · RVAD", "only if **NO and inotropes** fail"), W("e", "E · fluid", "RAP already **over 20**"), W("b", "B · balloon pump", "helps the **left** side"), W("d", "D · redo CABG", "not the **problem**")]),
 R("Take home. {a}A full right side and an empty left side after an LVAD means the right ventricle is failing. {answer}Start with nitric oxide.",
   [("a", "RV failure on LVAD: **NO** first, RVAD if needed")],
   "C · **Nitric oxide**"),
])
