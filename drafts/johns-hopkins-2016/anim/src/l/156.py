from sb import *
from atlas import *

G = 'fill="none" stroke="#E6B94F" stroke-width="14" stroke-linecap="round" opacity=".9"'
s1 = SVG("60 80 800 890", DEFS + root() + f"""
  <path id="cur" d="M524 600 C528 620 530 640 530 660 C536 720 542 790 550 860" {G}/>
  {lab("l-s", 80, 940, ["muscle: the septum"], (300, 800), "", frm=(200, 912))}
  {lab("l-r", 80, 560, ["right", "coronary", "cusp"], (384, 590), "s", frm=(150, 560), lh=30)}
  {lab("l-c", 600, 700, ["aortomitral", "curtain"], (534, 680), "hl", frm=(596, 692))}
  {lab("l-m", 600, 880, ["anterior", "mitral leaflet"], (548, 840), "", frm=(596, 872))}
""")
MIT = "M310 660 C340 760 560 760 590 660 C560 700 340 700 310 660 Z"
s2 = SVG("130 120 660 720", DEFS + root_top() + f"""
  <g id="mit"><path d="{MIT}" fill="#F1E6CB" stroke="#8C7A46" stroke-width="5" stroke-linejoin="round"/></g>
  <path id="cur2" d="M316 640 C380 690 520 690 584 640" {G}/>
  <path id="spread" d="M450 520 C450 580 450 640 450 720" fill="none" stroke="none"/>
  {lab("l-rc", 600, 200, ["right cusp:", "over the septum"], (450, 330), "s", frm=(596, 210), lh=30)}
  {lab("l-n", 140, 740, ["non-coronary"], (350, 560), "s", frm=(230, 716))}
  {lab("l-l", 680, 740, ["left"], (552, 560), "s", frm=(690, 716))}
  {lab("l-mv", 450, 820, ["anterior mitral leaflet"], cls="hl", anchor="middle")}
""")

save(156, "Aortic valve disease", "32.1", [
 Q("The question. Which of the following is true regarding embryology and anatomy of the aortic valve?",
   "Which is true regarding the **embryology and anatomy** of the aortic valve?"),
 A("The correct answer is {reveal}C. {state}Portions of the noncoronary and left coronary cusps are in continuity with the anterior leaflet of the mitral valve.",
   ["The free margin of the left cusp is 1.5 times longer than the hinge", "The aortic valve forms during the 12th week", "Parts of the noncoronary and left cusps are continuous with the anterior mitral leaflet",
    "The annulus is most robust at the right coronary sinus", "The valve layers are devoid of elastin, collagen and GAGs"], 2,
   "The **left and noncoronary cusps** continue into the **anterior mitral leaflet**."),
 DIV,
 D("Muscle here, curtain there",
   "{a}The aortic root, cut lengthwise. {s}On one side, the cusp is attached to muscle, the septum: the right coronary cusp. {c}On the other side there is no muscle at all. The cusp hangs from a sheet of fibrous tissue, {m}which runs straight on into the anterior leaflet of the mitral valve. This is the aortomitral curtain.",
   s1,
   [pulse("#rootL, #rootR", "a", times=1, scale=1.03, note="The aortic root in long section."),
    pulse("#roots", "s", times=2, scale=1.02, note="The right coronary cusp sits over the muscular septum."), show("#l-s", at=0.2), show("#l-r", at=1.2),
    drw("#cur", "c", dur=2.2, note="The aortomitral curtain: fibrous continuity between the two valves."), show("#l-c", at=0.8),
    show("#l-m", "m"), pulse("#rootm", at=0.2, times=2, scale=1.03)],
   hidden=["#l-s", "#l-r", "#l-c", "#l-m"]),
 D("The same, from above",
   "{t}From above, the right cusp lies in front, over the septum. {c}Behind, parts of the left and the noncoronary cusps meet the anterior mitral leaflet. {e}So infection, calcification and surgery on one valve often involve the other.",
   s2,
   [show("#l-rc", "t", note="Right coronary cusp: anterior, over the septum."),
    show("#mit", "c", note="Left and noncoronary cusps: continuous with the anterior mitral leaflet."), drw("#cur2", at=0.5, dur=1.4), show("#l-n", at=0.4), show("#l-l", at=0.8), show("#l-mv", at=1.2),
    flow("#spread", "e", count=5, dur=1.6, color="#5A7A2E", r=8, note="Endocarditis and calcification spread across the curtain.")],
   hidden=["#mit", "#l-rc", "#l-n", "#l-l", "#l-mv"]),
 R("Take home. {a}The aortic and mitral valves share a fibrous curtain. {answer}Parts of the noncoronary and left coronary cusps are continuous with the anterior mitral leaflet.",
   [("a", "Two valves, **one curtain**")],
   "C · **Continuity with the anterior mitral leaflet**"),
])
