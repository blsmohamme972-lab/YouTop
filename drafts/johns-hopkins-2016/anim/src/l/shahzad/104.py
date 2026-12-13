from sb import *
from atlas import *

svg = SVG("-190 40 1120 1060", heart() + f"""
  <ellipse id="hole" cx="490" cy="560" rx="22" ry="34" fill="#C9A4C2" stroke="#6B4160" stroke-width="4"/>
  <path id="sh" d="M560 560 L420 560" fill="none" stroke="none"/>
  <g id="tl"><path d="M-150 1000 L880 1000" stroke="#4E545B" stroke-width="6"/>
   {''.join(f'<path d="M{x} 986 L{x} 1014" stroke="#4E545B" stroke-width="5"/><text class="s" x="{x}" y="1050" text-anchor="middle">{t}</text>' for x, t in ((-150, "birth"), (60, "3 mo"), (260, "6 mo"), (660, "1 year")))}
   <rect id="wait" x="-150" y="966" width="810" height="20" rx="8" fill="#2F7D5B" opacity=".5"/>
   <circle id="go" cx="660" cy="976" r="22" fill="#2F7D5B"/></g>
  {lab("l-s", -170, 110, ["A VSD may close", "by itself"], (490, 560), "", frm=(100, 130))}
  {lab("l-w", -170, 110, ["no symptoms, low", "lung resistance: wait"], cls="good")}
  {lab("l-c", -170, 110, ["still open by one year:", "close it; the chance of", "closing falls after that"], cls="hl")}
""")

save(104, "Ventricular septal defect", "104", [
 Q("The question. By what age should an asymptomatic ventricular septal defect be closed electively?",
   "Elective closure of an **asymptomatic VSD**: by what age?"),
 A("The correct answer is {reveal}A. {state}By 1 year.",
   ["1 year", "6 months", "3 months", "At birth", "5 years"], 0,
   "By **1 year**."),
 DIV,
 D("Waiting for it to close",
   "{s}An isolated ventricular septal defect may close by itself. {w}A child without symptoms, and with a low pulmonary vascular resistance, is watched, in the hope of spontaneous closure. {c}If it is still open, it is closed electively by the age of one year. After that, the chance of spontaneous closure falls.",
   svg,
   [flow("#sh", "s", until="c", count=5, dur=1.4, color="#C0392B", r=8, note="Isolated VSD: spontaneous closure is possible."), to("#hole", at=0.4, scale=0.6, svgOrigin="490 560", dur=2.0), show("#l-s", at=0.3),
    show("#tl", "w", dur=0.6, note="Asymptomatic, low PVR: observe."), hide("#go", at=0.1, dur=0.1), hide("#l-s", dur=0.2), show("#l-w", at=0.3),
    show("#go", "c", pop=True, note="Elective closure by 1 year (book's answer)."), hide("#l-w", dur=0.2), show("#l-c", at=0.3)],
   hidden=["#tl", "#l-s", "#l-w", "#l-c"]),
 P("Who is repaired early",
   "{a}An infant with symptoms. {b}A child over six months with a raised pulmonary vascular resistance. {c}And canal and subarterial defects, which have no tendency to close.",
   [I("a", "**Symptoms**: repair early", tone="bad", icon="alert"), I("b", "Over 6 months with **high PVR**"), I("c", "**AV canal**, **subarterial**: never close")]),
 R("Take home. {a}Give a silent VSD the chance to close, but not for ever. {answer}Close it electively by one year.",
   [("a", "Silent VSD: watch, then **close by 1 year**")],
   "A · **1 year**"),
])
