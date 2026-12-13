from sb import *
from atlas import *
from parts import axes

LV = "M120 760 L260 760 C290 758 310 600 340 470 C370 330 440 280 520 290 C580 300 610 420 630 560 C650 700 670 756 700 760 L900 760"
svg = SVG("40 100 940 820", DEFS + axes(110, 800, 920, 180, "time", "LV pressure") + f"""
  <path id="lv" d="{LV}" fill="none" stroke="#C0392B" stroke-width="7"/>
  <path id="tan" d="M250 860 L420 160" stroke="#2F7D5B" stroke-width="6" stroke-dasharray="14 8"/>
  <circle id="pt" cx="328" cy="520" r="14" fill="#2F7D5B"/>
  <g id="fib"><rect x="640" y="200" width="260" height="60" rx="30" fill="#E7A193" stroke="#A9574A" stroke-width="4"/><path d="M670 230 L870 230" stroke="#C97868" stroke-width="4" stroke-dasharray="8 8"/></g>
  {lab("l-s", 440, 470, ["the steepest rise:", "max dP/dt"], cls="good", lh=34)}
  {lab("l-f", 640, 320, ["= how fast the", "fibres shorten"], cls="hl", lh=34)}
  {lab("l-n", 140, 906, ["normal ≈ 1600 mmHg/s; under 1200 in a sick ventricle"], cls="")}
""")

save(72, "Contractility", "72", [
 Q("The question. What is d P d t?", "**dP/dt** is defined as"),
 A("The correct answer is {reveal}E. {state}The rate of myocardial fibre shortening.",
   ["Rate of left atrial pressure change with time", "Rate of cardiac index with time", "Rate of myocardial fibre lengthening", "Rate of relaxation of myocardium", "Rate of myocardial fibre shortening"], 4,
   "dP/dt reflects how fast the **fibres shorten**."),
 DIV,
 D("The steepest point",
   "{p}This is left ventricular pressure through one beat. d P d t is how fast that pressure rises. {s}Its maximum, early in contraction, is the steepest part of the climb. {f}It is used as an index of contractility: how fast the muscle fibres shorten. {n}Normally about sixteen hundred millimetres of mercury per second; under twelve hundred in a diseased ventricle.",
   svg,
   [drw("#lv", "p", dur=2.0, ease="none", note="dP/dt: rate of change of ventricular pressure."),
    show("#tan", "s", dur=0.6, note="Max dP/dt: early in isovolumetric contraction."), show("#pt", at=0.3, pop=True), show("#l-s", at=0.4),
    show("#fib", "f", dur=0.5, note="An index of the initial velocity of fibre shortening."), to("#fib", at=0.6, scaleX=0.7, svgOrigin="770 230", dur=0.4, repeat=5, yoyo=True), show("#l-f", at=0.4),
    show("#l-n", "n", note="Normal max LV dP/dt ≈ 1600 mmHg/s; < 1200 with myocardial disease.")],
   hidden=["#lv", "#tan", "#pt", "#fib", "#l-s", "#l-f", "#l-n"]),
 WN("Why not the others? {a}It is ventricular, not atrial, pressure. {b}It is not cardiac index. {c}And it measures shortening, not lengthening or relaxation.",
    [W("a", "A · left atrial pressure", "**ventricular**"), W("b", "B · cardiac index", "**pressure** over time"), W("c", "C, D · lengthening, relaxation", "**shortening**")]),
 R("Take home. {a}A steep climb means a strong squeeze. {answer}d P d t reflects the rate of myocardial fibre shortening.",
   [("a", "Max dP/dt: **contractility**")],
   "E · **Rate of fibre shortening**"),
])
