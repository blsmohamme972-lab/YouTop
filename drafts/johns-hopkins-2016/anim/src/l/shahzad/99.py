from sb import *
from atlas import *
from parts import antibody

def plt(i, x, y):
    return (f'<g id="p{i}"><ellipse cx="{x}" cy="{y}" rx="80" ry="46" fill="#E9C46A" stroke="#8C6A1C" stroke-width="5"/>'
            f'<path d="M{x + 78} {y} l22 0 M{x - 78} {y} l-22 0" stroke="#2F7D5B" stroke-width="10" stroke-linecap="round"/></g>')
P = [(160, 300), (420, 300), (680, 300)]
NP = [(160, 640), (420, 640), (680, 640)]
svg = SVG("-190 100 1120 760", "".join(plt(i, x, y) for i, (x, y) in enumerate(P)) + "".join(plt(i + 3, x, y) for i, (x, y) in enumerate(NP)) + f"""
  <g id="fb">{''.join(f'<path d="M{x + 100} {y} L{x + 160} {y}" stroke="#B0584C" stroke-width="12" stroke-linecap="round"/>' for x, y in P[:2])}</g>
  <g id="ab">{''.join(f'<rect x="{x + 92}" y="{y - 20}" width="18" height="40" rx="6" fill="#2D6CB0"/><rect x="{x - 110}" y="{y - 20}" width="18" height="40" rx="6" fill="#2D6CB0"/>' for x, y in P)}</g>
  <g id="fn">{''.join(f'<path d="M{x + 100} {y} L{x + 160} {y}" stroke="#B0584C" stroke-width="12" stroke-linecap="round"/>' for x, y in NP[:2])}</g>
  <text class="mono" x="60" y="220">THE PATIENT'S PLATELETS</text>
  <text id="t-n" class="mono" x="60" y="560">FRESH PLATELETS, AFTER BYPASS</text>
  {lab("l-n", -170, 810, ["IIb/IIIa receptors join platelets through fibrinogen"], cls="s", lh=30)}
  {lab("l-a", -170, 810, ["abciximab blocks the receptors: no clot forms"], cls="bad", lh=30)}
  {lab("l-p", -170, 810, ["fresh platelets bring working receptors"], cls="good", lh=30)}
""")

save(99, "Antiplatelet agents and surgery", "99", [
 Q("The question. A patient given abciximab (ReoPro) before a failed stenting attempt is rushed to coronary surgery. What should the anaesthetist order, beyond the routine?",
   "Given **abciximab (ReoPro)**, then rushed to **CABG**. Also order"),
 A("The correct answer is {reveal}C. {state}Platelets.",
   ["Aprotinin", "An extra 10 units of blood", "Platelets", "Cryoprecipitate", "Fibrinogen"], 2,
   "Order **platelets**."),
 DIV,
 D("Platelets that cannot hold hands",
   "{n}Platelets stick together through their glycoprotein IIb/IIIa receptors, joined by fibrinogen. {a}Abciximab blocks those receptors, so the platelets cannot aggregate, and bleeding after bypass is exaggerated. {p}The defect is in platelet function. The remedy is fresh platelets, given after bypass.",
   svg,
   [show("#fb", "n", dur=0.6, note="GP IIb/IIIa receptors bind fibrinogen: aggregation."), show("#l-n", at=0.3),
    show("#ab", "a", pop=True, stagger=0.1, note="Abciximab: GP IIb/IIIa receptor blockade."), hide("#fb", at=0.6, dur=0.6), hide("#l-n", dur=0.2), show("#l-a", at=0.3),
    show("#p3, #p4, #p5", "p", stagger=0.2, note="Platelet transfusion after bypass restores function."), show("#t-n", at=0.2), show("#fn", at=1.0, dur=0.6), hide("#l-a", dur=0.2), show("#l-p", at=0.3)],
   hidden=["#p3", "#p4", "#p5", "#fn", "#fb", "#ab", "#t-n", "#l-n", "#l-a", "#l-p"]),
 WN("Why not the others? {b}Extra blood replaces what is lost, but does not restore clotting. {d}Cryoprecipitate {e}and fibrinogen are not what is missing, {a}and aprotinin does not reverse the receptor blockade.",
    [W("b", "B · extra blood", "does not restore **clotting**"), W("d", "D, E · cryo, fibrinogen", "not what is **missing**"), W("a", "A · aprotinin", "does not reverse the **blockade**")]),
 R("Take home. {a}Blocked receptors need new platelets. {answer}Order platelets.",
   [("a", "IIb/IIIa blocker before CABG: **platelets**")],
   "C · **Platelets**"),
])
