from sb import *
from atlas import *

DISC = lambda i, x, y: f'<g id="{i}"><ellipse cx="{x}" cy="{y}" rx="50" ry="14" fill="#9AA0A8" stroke="#4E545B" stroke-width="5"/><path d="M{x - 40} {y} L{x + 40} {y}" stroke="#4E545B" stroke-width="4"/></g>'
WEAK = dict(scale=1.012, svgOrigin="600 660", dur=0.6, yoyo=True, ease="sine.inOut")
svg = SVG("-190 30 1120 960", heart() + DISC("mm", 655, 456) + DISC("am", 572, 392) + f"""
  <path id="pale" d="M688 462 C716 540 706 650 654 740 C624 798 584 846 552 858 C522 800 508 700 510 610 C511 550 520 500 540 462 Z" fill="#B7BCC4" opacity="0"/>
  <g id="tear"><path d="M736 470 L752 486 L738 500 L756 516" fill="none" stroke="#7C1D1D" stroke-width="8" stroke-linecap="round"/></g>
  {lab("l-r", -170, 110, ["Rheumatic disease has", "damaged both valves,", "and the heart, for years"], cls="")}
  {lab("l-v", -170, 110, ["Both valves are", "replaced"], cls="hl")}
  {lab("l-f", -170, 110, ["the long-burdened", "ventricle fails: acute", "heart failure"], cls="bad")}
  {lab("l-t", -170, 860, ["also a hazard: rupture at the AV junction"], cls="s", lh=30)}
""")

save(127, "Double valve replacement", "127", [
 Q("The question. A 55-year-old woman is to have double valve replacement for rheumatic aortic and mitral disease. Which statement is correct?",
   "**Double valve replacement** for rheumatic disease: which is correct?"),
 A("The correct answer is {reveal}C. {state}The most common mode of early death is acute heart failure.",
   ["Nonrheumatic: better long-term survival", "Adding CABG reduces mortality", "Early death: mostly acute heart failure", "Early tricuspid regurgitation is common", "Mechanical: worse long-term survival"], 2,
   "Early death: **acute heart failure**."),
 DIV,
 D("The ventricle, not the valves",
   "{r}Rheumatic disease has usually damaged both valves, and the heart, over many years. {v}Both valves are replaced. {f}The commonest mode of early death is acute heart failure: the long-burdened ventricle fails, not the new valves. {t}Rupture at the atrioventricular junction, with bleeding, is another recognised early hazard.",
   svg,
   [show("#l-r", "r", note="Rheumatic aortic and mitral disease."),
    show("#mm", "v", pop=True, note="Double valve replacement."), show("#am", at=0.4, pop=True), hide("#l-r", dur=0.2), show("#l-v", at=0.3),
    to("#pale", "f", opacity=0.5, dur=1.4, note="Commonest early death: acute heart failure."), to("#lv", at=0.3, **WEAK, repeat=4), hide("#l-v", dur=0.2), show("#l-f", at=0.3),
    show("#tear", "t", pop=True, note="AV junction rupture: another early hazard."), show("#l-t", at=0.3)],
   hidden=["#mm", "#am", "#tear", "#l-r", "#l-v", "#l-f", "#l-t"]),
 P("The other statements",
   "{a}Adding coronary bypass does not reduce operative mortality; it roughly doubles it. {b}Tricuspid regurgitation tends to develop over the years after surgery, not early.",
   [I("a", "Adding CABG: mortality **roughly doubles**", tone="bad", icon="alert"), I("b", "Tricuspid regurgitation: **late**, not early")]),
 R("Take home. {a}After years of rheumatic disease, the ventricle is the weak point. {answer}Early death is mostly acute heart failure.",
   [("a", "DVR: protect the **ventricle**")],
   "C · **Acute heart failure**"),
])
