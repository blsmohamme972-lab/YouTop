from sb import *
from atlas import *

BAND = lambda i, x, y: f'<g id="{i}"><ellipse cx="{x}" cy="{y}" rx="9" ry="29" fill="none" stroke="#25282D" stroke-width="8"/></g>'
svg = SVG("-170 40 1100 920", heart("hlhs") + f"""
  <g id="stent"><path d="M628 256 L662 262 M630 240 L664 246 M632 224 L666 230 M634 208 L668 214 M628 262 L634 200 M662 264 L668 204" stroke="#FBF9F4" stroke-width="4" fill="none"/></g>
  {BAND("bd1", 330, 254)}{BAND("bd2", 730, 252)}
  <path id="ff" d="M480 380 C500 320 540 290 566 270 L642 262 L652 200 C700 190 745 290 742 396" fill="none" stroke="none"/>
  <path id="fr" d="M652 200 C610 150 520 148 474 190 C452 212 446 230 446 240 C426 290 424 350 440 420" fill="none" stroke="none"/>
  <g id="pinch"><path d="M596 118 L618 150 L640 118 Z M596 208 L618 176 L640 208 Z" fill="#25282D"/></g>
  {lab("l-h", -150, 130, ["Hypoplastic left heart:", "the ductus feeds", "the body"], cls="")}
  {lab("l-s", -150, 130, ["Hybrid stage I:", "a stent in the ductus,", "bands on both", "pulmonary arteries"], cls="hl")}
  {lab("l-r", -150, 640, ["blood for the head", "and the coronaries", "runs backwards"], cls="hl")}
  {lab("l-c", -150, 830, ["a narrowing there:", "reverse coarctation"], cls="bad")}
""")

save(362, "Hypoplastic left heart syndrome", "76.3", [
 Q("The question. Which is correct regarding stage one reconstruction for hypoplastic left heart syndrome?",
   "Which is correct regarding **stage I** reconstruction for HLHS?"),
 A("The correct answer is {reveal}E. {state}The hybrid stage one repair is associated with reverse coarctation.",
   ["DHCA is required for stage I techniques", "The interatrial septum is carefully fenestrated to calibrate shunting", "The aortotomy is carried under the arch just proximal to the ductus",
    "The proximal end of the Sano shunt is performed with the heart beating", "The hybrid stage I repair is associated with reverse coarctation"], 4,
   "Hybrid stage I: beware **reverse coarctation**."),
 DIV,
 D("Blood that runs backwards",
   "{h}In hypoplastic left heart syndrome the right ventricle does all the work, and the ductus carries blood to the body. {s}The hybrid approach avoids bypass: a stent holds the ductus open, and both pulmonary arteries are banded. {r}But blood for the head and the coronary arteries must then run backwards, round the small arch, into the thread-like ascending aorta. {c}A narrowing on that path is a reverse coarctation. It starves the brain and the heart.",
   svg,
   [flow("#ff", "h", until="r", count=5, dur=1.8, color="#8E5C80", r=8, note="HLHS: the ductus carries the systemic circulation."), show("#l-h", at=0.2),
    show("#stent", "s", dur=0.6, note="Hybrid stage I: ductal stent and bilateral pulmonary artery bands."), show("#bd1, #bd2", at=1.6, pop=True), hide("#l-h", dur=0.2), show("#l-s", at=0.3),
    flow("#fr", "r", until="c", count=5, dur=1.8, color="#C0392B", r=8, note="Retrograde flow through the arch to the head and coronaries."), show("#l-r", at=0.3),
    show("#pinch", "c", pop=True, note="Reverse coarctation: obstruction to that retrograde flow."), show("#l-c", at=0.3), pulse("#asc", at=0.6, times=3, scale=1.0), to("#asc .body, #asc .hi", at=0.6, stroke="#8A8FA3", dur=1.2)],
   hidden=["#stent", "#bd1", "#bd2", "#pinch", "#l-h", "#l-s", "#l-r", "#l-c"]),
 WN("Why not the others? {a}Regional perfusion can replace circulatory arrest. {b}The atrial septum is widely excised. {c}The aortotomy runs beyond the ductus. {d}The proximal Sano anastomosis is usually done with the heart arrested.",
    [W("a", "A · DHCA required", "regional perfusion can replace it"), W("b", "B · careful fenestration", "the septum is **widely excised**"), W("c", "C · proximal to the ductus", "carried **beyond** it"), W("d", "D · heart beating", "usually **arrested**")]),
 R("Take home. {a}After a hybrid, the arch is fed backwards. {answer}The hybrid stage one repair is associated with reverse coarctation.",
   [("a", "Stent + bands: the arch fills **backwards**")],
   "E · **Reverse coarctation**"),
])
