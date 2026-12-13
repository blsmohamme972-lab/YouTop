from sb import *
from atlas import *
from parts import badge
from opcab import opcab

svg = SVG("-200 0 1640 960", opcab() + f"""
  {badge("b-g", 900, 300, "grafts ≈3.2 vs 3.3 (NS)", "#2D6CB0")}
  {badge("b-c", 900, 400, "30-day composite: 15%, 17%", "#2F7D5B")}
  {badge("b-n", 900, 480, "no significant difference", "#2F7D5B")}
  {lab("l-d", 900, 90, ["Best Bypass Surgery:", "341 high-risk patients,", "EuroSCORE 5 or more,", "three-vessel disease"], cls="hl")}
""")

save(198, "Best Bypass Surgery trial", "198", [
 Q("The question. The Best Bypass Surgery trial compared on-pump and off-pump surgery in high-risk patients. Which statement is correct?",
   "**Best Bypass Surgery** trial: which is correct?"),
 A("The correct answer is {reveal}C. {state}There was no significant difference in the composite primary outcome at thirty days.",
   ["Primary outcome: all-cause mortality", "Fewer grafts off pump", "No significant difference in the composite at 30 days", "Fewer strokes off pump", "More MIs off pump"], 2,
   "**No significant difference** at 30 days."),
 DIV,
 D("High risk, two ways",
   "{d}Three hundred and forty-one high-risk patients with three-vessel disease were randomised. {o}Half were operated on pump, {f}half off pump, on the beating heart. {g}The number of grafts was about the same. {c}And the composite outcome at thirty days, fifteen and seventeen percent, did not differ significantly.",
   svg,
   [show("#l-d", "d", note="341 patients, EuroSCORE ≥ 5, 3-vessel disease."),
    show("#pump", "o", dur=0.8, note="On pump."),
    hide("#pump", "f", dur=0.5), show("#stab", at=0.4, dur=0.6, note="Off pump: beating heart."), pulse("#vent", at=0.8, times=3, scale=1.03),
    drw("#gr path", "g", dur=1.4, stagger=0.3, note="Grafts per patient ≈3.2 vs 3.3 (NS); fewer lateral-wall grafts off pump."), show("#b-g", at=1.2, pop=True),
    show("#b-c", "c", pop=True, note="30-day composite 15% and 17%: no significant difference."), show("#b-n", at=0.6, pop=True)],
   hidden=["#pump", "#stab", "#b-g", "#b-c", "#b-n", "#l-d"]),
 P("What the composite held", "{a}The primary outcome was not death alone: it combined death, infarction, cardiac arrest, low output, stroke and reintervention. {b}None of its parts differed significantly. {c}Later follow-up saw more deaths after off-pump surgery, a finding to test in larger trials.",
   [I("a", "Death, MI, arrest, low output, stroke, **reintervention**"), I("b", "**No component** differed"), I("c", "Later: **more deaths off pump** (secondary)", tone="hl")]),
 R("Take home. {a}Same number of grafts, and no single part differed. {answer}No significant difference in the composite at thirty days.",
   [("a", "Grafts **≈3.2 vs 3.3**")],
   "C · **No significant difference** at 30 days"),
])
