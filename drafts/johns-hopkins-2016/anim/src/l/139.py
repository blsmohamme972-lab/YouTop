from sb import *
from atlas import *

TOP, BOT = 420, 560
W = 'fill="#D9584A" stroke="#8C2B21" stroke-width="4"'
SH = "M360 490 L640 490"
svg = SVG("0 60 1000 860", f"""
  {DEFS}<rect x="30" y="{TOP - 44}" width="380" height="44" {W}/><rect x="590" y="{TOP - 44}" width="380" height="44" {W}/><rect x="30" y="{BOT}" width="940" height="44" {W}/>
  <rect x="30" y="{TOP}" width="940" height="{BOT - TOP}" fill="{RED}"/><rect id="dist" x="300" y="{TOP}" width="670" height="{BOT - TOP}" fill="#E9C9C0"/>
  {vol("M30 604 L970 604 L970 760 C700 800 300 800 30 760 Z", "mus", "myo", lx=.3, ly=.2)}
  <path id="dull" d="M420 606 L968 606 L968 758 C800 782 600 790 420 786 Z" fill="#6E7FA8"/>
  <g id="snare"><path d="M270 330 L270 640" stroke="#4E545B" stroke-width="13" stroke-linecap="round"/><path d="M270 330 L270 640" stroke="#CBD0D5" stroke-width="6" stroke-linecap="round"/></g>
  <g id="pool">{vol("M400 420 C380 360 430 330 500 334 C570 330 620 360 600 420 Z", "art", lx=.4, ly=.3)}</g>
  <g id="shunt"><path d="{SH}" stroke="#5B6470" stroke-width="58" stroke-linecap="round" fill="none"/><path d="{SH}" stroke="#F4F6F9" stroke-width="48" stroke-linecap="round" fill="none"/><path d="{SH}" stroke="{RED}" stroke-width="26" fill="none"/>
    <path d="M500 462 L500 250" stroke="#2D6CB0" stroke-width="5"/><rect x="484" y="226" width="32" height="26" rx="6" fill="#2D6CB0"/></g>
  <path id="f1" d="M30 490 L970 490" fill="none" stroke="none"/>
  <g id="graft">{tube("M860 110 C760 150 560 220 500 400", 46, "art", cap="round")}</g>
  <text class="mono" x="44" y="850">CORONARY ARTERY, OPENED</text>
  {lab("l-i", 600, 860, ["no flow: ischaemia"], (700, 700), "bad", frm=(690, 836))}
  {lab("l-b", 620, 330, ["blood in the field"], (560, 370), "bad", frm=(614, 322))}
  {lab("l-s", 60, 250, ["shunt: flow continues,", "the field is dry"], (400, 480), "good", frm=(200, 300))}
""")

save(139, "Off-pump coronary bypass", "28.4", [
 Q("The question. Intracoronary shunts should be used according to which of the following criteria?",
   "**Intracoronary shunts** should be used:"),
 A("The correct answer is {reveal}E. {state}Routinely, after thorough simulator training.",
   ["Rarely due to high risk of endothelial damage", "Selectively based on arterial size", "Selectively based on artery location", "Selectively based on ischemia during vessel occlusion", "Routinely after thorough simulator training"], 4,
   "Shunts: **routinely**, after **simulator training**."),
 DIV,
 D("A bridge inside the artery",
   "{o}To sew a graft on a beating heart, the coronary artery is opened. {x}If it is simply occluded, the muscle beyond gets no blood, and blood still wells into the field. {s}A shunt is a small soft tube, slipped into the opening. Blood runs through it to the muscle, {d}and the field stays dry while the graft is sewn. {g}By this book, it is used every time, once the surgeon has practised on a simulator.",
   svg,
   [show("#snare", "x", pop=True, note="Occlusion alone: the muscle beyond is ischaemic."), show("#dist", at=0.3, dur=0.6), show("#dull", at=0.5, opacity=0.45, dur=0.8), show("#l-i", at=0.7), show("#pool", at=1.4, pop=True), show("#l-b", at=1.7),
    hide("#snare, #pool, #l-b, #l-i", "s", dur=0.3), show("#shunt", at=0.2, dur=0.6, note="A shunt carries blood across the opening."), hide("#dist", at=0.8, dur=0.6), hide("#dull", at=0.8, dur=0.8), flow("#f1", at=0.8, count=7, dur=1.8, color="#B4342A", r=7), show("#l-s", at=0.9),
    drw("#graft path", "g", dur=1.6, note="The book uses a shunt routinely, after thorough simulator training.")],
   hidden=["#dist", "#dull", "#snare", "#pool", "#shunt", "#l-i", "#l-b", "#l-s"]),
 P("Why every time",
   "{a}A shunt prevents ischaemia during the anastomosis. {b}It gives a dry field, and holds the artery open for the stitches. {c}Its one risk is injury to the endothelium. Gentle technique, learned on a simulator, avoids it.",
   [I("a", "**No ischaemia** while sewing"), I("b", "A **dry field**; the artery held open"), I("c", "Risk: **endothelial injury**, avoided by trained, gentle hands")]),
 R("Take home. {a}A shunt keeps the muscle perfused while the graft is sewn. {answer}Use it routinely, after thorough simulator training.",
   [("a", "Perfusion kept, field dry")],
   "E · **Routinely, after simulator training**"),
])
