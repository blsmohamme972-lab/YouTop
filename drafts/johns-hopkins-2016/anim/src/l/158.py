from sb import *
from atlas import *

Lc, Rc = cusp_d(450, 640, 78, "closed"); Lp, Rp = cusp_d(450, 640, 78, "prolapse")
svg = SVG("60 80 800 860", DEFS + root() + f"""
  <path id="jet" d="M452 640 C446 700 440 780 436 880" fill="none" stroke="none"/>
  <g id="tape"><path d="M322 500 L578 500 M322 484 L322 516 M578 484 L578 516" stroke="#25282D" stroke-width="5" fill="none"/></g>
  {lab("l-n", 80, 200, ["Closed valve:", "the cusps meet"], cls="good")}
  {lab("l-t", 620, 470, ["root: normal", "size"], (578, 500), "s", frm=(616, 470), lh=30)}
  {lab("l-p", 80, 200, ["A long cusp", "prolapses"], (430, 650), "bad", frm=(200, 250))}
  {lab("l-j", 600, 800, ["blood falls back", "in diastole"], (440, 800), "bad", frm=(596, 792))}
""")

save(158, "Aortic valve disease", "32.3", [
 Q("The question. Which is true regarding aortic insufficiency?",
   "Which is true regarding **aortic insufficiency**?"),
 A("The correct answer is {reveal}A. {state}Isolated insufficiency is usually due to structural abnormalities of the valve, causing leaflet elongation and prolapse.",
   ["Isolated AI: structural valve abnormality with leaflet elongation and prolapse", "Acute severe AI can be managed with delayed elective operation", "The dilating ventricle has an increased diameter to wall-thickness ratio",
    "Chronic AI decreases stiffness and enhances relaxation", "Chronic AI: narrowed pulse pressure, preserved coronary perfusion"], 0,
   "Isolated AI: **elongated cusps that prolapse**."),
 DIV,
 D("A cusp too long",
   "{n}In diastole, the cusps of a healthy valve meet and hold the blood up in the aorta. {t}In isolated insufficiency the root is a normal size. The fault is in the valve itself. {p}A cusp has grown too long. It sags below its partner and prolapses, {j}and blood falls back into the ventricle with every diastole.",
   svg,
   [show("#l-n", "n", note="A competent valve: the cusps coapt."),
    show("#tape", "t", note="Isolated insufficiency: the root is normal; the valve is abnormal."), show("#l-t", at=0.3),
    to("#rootL path", "p", attr={"d": Lp}, dur=1.2, ease="power2.inOut", note="An elongated cusp prolapses."), hide("#l-n", dur=0.2), show("#l-p", at=0.6),
    flow("#jet", "j", count=7, dur=1.2, color="#C0392B", r=9, note="Regurgitation in diastole."), show("#l-j", at=0.3)],
   hidden=["#tape", "#l-n", "#l-t", "#l-p", "#l-j"]),
 CH("What the leak does, over years",
    "{a}The ventricle takes the extra volume, so it dilates and grows eccentrically. {b}The pulse pressure widens, and the diastolic pressure falls. {c}So less blood reaches the coronary arteries in diastole.",
    [{"cue": "a", "text": "Volume load: the ventricle **dilates** (eccentric hypertrophy)"}, {"cue": "b", "text": "**Wide** pulse pressure, low diastolic pressure", "tone": "hl"}, {"cue": "c", "text": "**Less** diastolic coronary perfusion", "tone": "bad"}]),
 P("When it is acute",
   "{a}Acute severe insufficiency is an emergency: {b}most patients need an urgent operation.",
   [I("a", "Acute severe AI: **no time to adapt**", icon="alert"), I("b", "**Urgent** operation", icon="check")]),
 R("Take home. {a}A normal root with a leaking valve means the cusps are at fault. {answer}Isolated insufficiency is usually due to leaflet elongation and prolapse.",
   [("a", "Normal root, leaking valve: **the cusps**")],
   "A · **Leaflet elongation and prolapse**"),
])
