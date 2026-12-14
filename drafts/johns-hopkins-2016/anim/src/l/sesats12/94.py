from sb import *
from atlas import *
from cabgk import *
from propk import *
from devk import *

hs = SVG("100 40 820 920", heart() + pivsd() + lab("l-r", 110, 880, ["venous pressure", "18"], (250, 430)) + lab("l-l", 690, 900, ["wedge", "30"], (680, 380)))
circ = SVG("190 100 640 1150", ecmo() + txt(420, 1210, "pump") + txt(600, 1210, "oxygenator"))

save(94, "Support for a septal rupture", "94", [
 Q("The question. A man is in shock from a post-infarction ventricular septal defect, with pulmonary oedema on eighty percent oxygen. Venous pressure eighteen, wedge pressure thirty. The best mechanical support?",
   "Shock from a **post-infarction VSD**, on a balloon pump. Intubated, FiO2 0.8, pulmonary oedema. **CVP 18**, PA 42/32, **wedge 30**, SvO2 75%.", ask="The best mechanical circulatory support?"),
 A("The answer is {reveal}A. {state}Veno-arterial ECMO.",
   ["Veno-arterial ECMO", "Percutaneous left ventricular assist device", "Percutaneous right ventricular assist device", "Implantable LVAD"], 0,
   "**Veno-arterial ECMO**: both ventricles and the lungs."),
 DIV,
 D("Both sides fail",
   "{v}The septum has ruptured: blood crosses from the left ventricle to the right. {b}Both sides fail: a wedge pressure of thirty and a venous pressure of eighteen. {l}The lungs are flooded, and he is hypoxic.",
   hs,
   [show("#vsd", "v", pop=True), flow("#f-vsd", "v", at=.5, color="#D9584A", r=8, count=6, dur=1.4, note="Left to right, with every beat."),
    show("#l-l, #l-r", "b", stagger=.4, note="Both sides are failing."), note("Flooded lungs. SvO2 is falsely reassuring.", "l")]),
 D("Drain, oxygenate, return",
   "{d}Veno-arterial ECMO drains the right atrium, {o}adds oxygen outside the body, {r}and returns the blood to the aorta. {s}It rests the right heart, does the work of the lungs and carries the circulation until repair.",
   circ,
   [to("#ec-rotor", rotation=360, transformOrigin="50% 50%", repeat=40, dur=.8, ease="none"),
    flow("#f-ec-drain", "d", color="#5B6EBA", r=7, count=7, dur=2.6, note="Blue blood is drained from the right atrium."),
    flow("#f-ec-ox", "o", color="#8E5C80", r=7, count=2, dur=.8), pulse("#ec-oxy", "o", times=2, note="Oxygen is added outside the body."),
    flow("#f-ec-ret", "r", color="#D9584A", r=7, count=8, dur=3.2, note="Red blood returns to the aorta."),
    note("Heart, lungs and circulation: all supported.", "s")]),
 WN("{a}A left-sided pump supports one ventricle, adds no oxygen, and can pull blue blood across. {b}A right-sided pump floods the lungs further. {c}An implanted pump is no better.",
    [W("a", 1, "Left side only, **no oxygen**; pulls blue blood across."), W("b", 2, "Pumps **more blood** into flooded lungs."), W("c", 3, "Left side only; **no oxygenation**.")]),
 R("Take home. {a}A septal rupture makes both ventricles fail and floods the lungs. {b}Only ECMO supports both sides and adds oxygen. {answer}Veno-arterial ECMO.",
   [("a", "Septal rupture: **both sides fail**, lungs flood"), ("b", "ECMO: **both ventricles** and **oxygen**")],
   "**Veno-arterial ECMO**"),
])
