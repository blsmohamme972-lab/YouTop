from sb import *

def bottle(bid, x, base=450, k=1.35):
    y = base
    f = lambda v: round(v * k, 1)
    return f'''<g id="{bid}">
    <rect x="{x-f(17)}" y="{y-f(196)}" width="{f(34)}" height="{f(18)}" rx="5" fill="#C9D1DA"/>
    <rect x="{x-f(13)}" y="{y-f(180)}" width="{f(26)}" height="{f(30)}" fill="#1E242E" stroke="rgba(255,255,255,.55)" stroke-width="3"/>
    <rect x="{x-f(36)}" y="{y-f(152)}" width="{f(72)}" height="{f(152)}" rx="16" fill="#1E242E" stroke="rgba(255,255,255,.55)" stroke-width="3"/>
    <rect x="{x-f(29)}" y="{y-f(92)}" width="{f(58)}" height="{f(84)}" rx="10" fill="#B91C1C"/>
    <rect x="{x-f(29)}" y="{y-f(132)}" width="{f(58)}" height="{f(30)}" rx="6" fill="rgba(255,255,255,.14)"/>
    <circle cx="{x}" cy="{y-f(232)}" r="28" fill="#F87171"/><path d="M{x-13} {y-f(232)} L{x+13} {y-f(232)} M{x} {y-f(232)-13} L{x} {y-f(232)+13}" stroke="#0C0B0A" stroke-width="6" stroke-linecap="round"/>
  </g>'''

BR6 = "M140 500 L140 522 L450 522 L450 500"
BR12 = "M140 500 L140 522 L760 522 L760 500"
svg = SVG("0 90 900 600", f"""
  <path class="axis" d="M90 450 L830 450"/>
  <g class="thin"><path d="M140 450 L140 466"/><path d="M450 450 L450 466"/><path d="M760 450 L760 466"/></g>
  {bottle("b1", 140)}
  {bottle("b2", 450)}
  <path id="br" d="{BR6}" fill="none" stroke="#F87171" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>
  <text id="t0" class="s" x="140" y="570" text-anchor="middle">0 h</text>
  <text id="t6" class="bad" x="450" y="570" text-anchor="middle">6 h</text>
  <text id="t12" class="good" x="760" y="570" text-anchor="middle">12 h</text>
  <g id="no"><circle cx="330" cy="640" r="24" fill="#F87171"/><path d="M320 630 L340 650 M340 630 L320 650" stroke="#0C0B0A" stroke-width="5" stroke-linecap="round"/><text class="bad" x="368" y="652">Too close: not major</text></g>
  <g id="yes"><circle cx="330" cy="640" r="24" fill="#4ADE80"/><path d="M319 641 L327 649 L342 632" fill="none" stroke="#0C0B0A" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><text class="good" x="368" y="652">Major criterion</text></g>
""")

save(186, "Infective endocarditis", "38.1", [
 Q("The question. Which of these is not a major Duke criterion for the diagnosis of endocarditis?",
   "Which of the following is **not** a **major Duke criterion** for the diagnosis of endocarditis?"),
 A("The correct answer is {reveal}B: persistently positive blood cultures drawn 6 hours apart. {state}Six hours is too short: the cultures must be at least 12 hours apart.",
   ["Two separate blood cultures positive for Streptococcus bovis", "Persistently positive blood cultures drawn 6 h apart",
    "Oscillating intracardiac mass on valve", "New valvular regurgitation", "Single positive blood culture for Coxiella burnetii"], 1,
   "Persistently positive cultures count as major only when drawn **at least 12 hours apart**."),
 DIV,
 D("Persistent means 12 hours",
   "{b1}A first positive culture. {b2}A second, 6 hours later: {no}too close to prove a persistent bacteraemia. {slide}Draw them at least 12 hours apart, {yes}and it becomes a major criterion.",
   svg,
   [show("#b1", "b1", pop=True, note="A first culture grows the organism."), show("#t0"),
    show("#b2", "b2", pop=True), show("#t6"),
    drw("#br", "no", dur=0.6, note="Six hours apart: not enough to call the bacteraemia persistent."), show("#no", at=0.4, pop=True),
    hide("#no, #t6", "slide", dur=0.3),
    to("#b2", x=310, dur=1.4, ease="power2.inOut", note="At least 12 hours between the cultures."),
    to("#br", attr={"d": BR12}, stroke="#4ADE80", dur=1.4), show("#t12", at=1.0),
    show("#yes", "yes", pop=True, note="Persistently positive cultures, 12 hours apart: a major criterion.")]),
 F("The heart's side of the criteria",
   "The other major criterion is found in the heart: {veg}an oscillating mass on a valve, {jet}or new regurgitation.",
   "lib:images/braunwald/fig-14.73.jpg", "Braunwald's Heart Disease, Fig. 14.73",
   [M("ring", "veg", x=0.132, y=0.232, r=0.05, label="Oscillating mass", tone="hl", side="bottom"),
    M("pointer", "jet", x=0.47, y=0.2, label="New regurgitation", side="bottom")],
   crop={"x": 0, "y": 0, "w": 0.61, "h": 0.375}),
 P("The major criteria",
   "So the major criteria are these. {a}A typical organism in two separate cultures. {b}Persistently positive cultures. {c}A single culture positive for Coxiella. {d}And endocardial involvement on echo.",
   [I("a", "Typical organism in 2 separate cultures", "Viridans streptococci, Strep. bovis, HACEK, Staph. aureus, enterococci"),
    I("b", "Persistently positive cultures", "At least 12 h apart; or all of 3, or most of 4 or more, over at least 1 h"),
    I("c", "One culture positive for Coxiella burnetii", "Or a phase I IgG titre above 1:800"),
    I("d", "Endocardial involvement", "Vegetation, abscess, new prosthetic dehiscence, or new regurgitation")]),
 R("Take home. {a}Two kinds of major criteria: positive blood cultures, and an infected endocardium. {answer}Cultures only 6 hours apart are not persistent.",
   [("a", "Major criteria: **blood cultures** and **endocardial involvement**")],
   "B · Cultures drawn **6 h apart** are not a major criterion"),
])
