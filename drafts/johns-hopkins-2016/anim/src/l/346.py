from sb import *
from atlas import *
from parts import badge

CONF = tube("M150 470 L880 470", 34, "art", "conf", cap="round")
svg = SVG("-130 -20 1090 1010", ext(veins=False, back=CONF) + f"""
  <g id="sup">{tube("M870 466 C930 320 900 150 720 96 C580 60 420 66 330 110", 24, "art", cap="round")}</g>
  <g id="inf">{tube("M560 880 L560 990", 24, "art", cap="round")}</g>
  <path id="dia" d="M180 950 C400 920 700 920 920 950" fill="none" stroke="#767D86" stroke-width="5" stroke-dasharray="12 10"/>
  <path id="fc" d="M880 470 C700 470 420 470 300 480" fill="none" stroke="none"/>
  <path id="fs" d="M870 466 C930 320 900 150 720 96 C580 60 420 66 330 110" fill="none" stroke="none"/>
  <path id="fi" d="M700 470 C620 600 570 800 560 990" fill="none" stroke="none"/>
  {badge("b-s", -112, 60, "supracardiac: about half", "#B4452F")}{badge("b-c", -112, 130, "cardiac", "#C98A1B")}{badge("b-i", -112, 200, "infracardiac", "#2D6CB0")}{badge("b-m", -112, 270, "mixed: 10%", "#2F7D5B")}
  {lab("l-v", 800, 620, ["the four veins", "join behind", "the heart"], cls="s", lh=30)}
  {lab("l-a", -112, 760, ["an atrial opening", "is essential"], (300, 520), "hl", frm=(60, 740))}
  <text class="mono" x="700" y="984">DIAPHRAGM</text>
""")

save(346, "Total anomalous pulmonary venous connection", "73.1", [
 Q("The question. Which is true regarding the anatomic classification of total anomalous pulmonary venous connection?",
   "Which is true regarding the **classification of TAPVC**?"),
 A("The correct answer is {reveal}D. {state}The mixed form occurs in 10 percent.",
   ["Supracardiac form occurs in 10 to 15 percent", "Cardiac form occurs in 40 to 50 percent", "Infracardiac form occurs in 20 to 25 percent", "Mixed form occurs in 10 percent", "An interatrial septal defect is not necessary to sustain life"], 3,
   "**Mixed** TAPVC: about **10%**."),
 DIV,
 D("Four ways home",
   "{v}In this anomaly, the pulmonary veins do not reach the left atrium. They join behind the heart, and drain somewhere else. {s}Supracardiac: up a vertical vein to the innominate vein. This is the commonest form, close to half. {c}Cardiac: straight into the coronary sinus or the right atrium. {i}Infracardiac: down through the diaphragm. {m}Mixed, at more than one level: about 10 percent. {a}In every form, an opening between the atria is essential.",
   svg,
   [pulse("#conf", "v", times=2, scale=1.02, note="The pulmonary veins join behind the heart, not into the left atrium."), show("#l-v", at=0.2),
    drw("#sup path", "s", dur=1.4, note="Supracardiac: the commonest form, close to half."), flow("#fs", at=1.0, until="c", count=4, dur=1.6, color="#C0392B", r=7), show("#b-s", at=0.4, pop=True), hide("#l-v", dur=0.2),
    flow("#fc", "c", until="i", count=4, dur=1.4, color="#C0392B", r=7, note="Cardiac: to the coronary sinus or the right atrium."), show("#b-c", at=0.3, pop=True),
    drw("#inf path", "i", dur=0.8, note="Infracardiac: below the diaphragm."), flow("#fi", at=0.4, until="m", count=4, dur=1.6, color="#C0392B", r=7), show("#b-i", at=0.3, pop=True),
    show("#b-m", "m", pop=True, note="Mixed: about 10 percent."), pulse("#sup, #inf", at=0.3, times=2, scale=1.02),
    pulse("#ra", "a", times=2, scale=1.03, note="An interatrial communication is the only route to the left heart."), show("#l-a", at=0.2)],
   hidden=["#b-s", "#b-c", "#b-i", "#b-m", "#l-v", "#l-a"]),
 P("Why the opening matters",
   "{a}All the blood, red and blue, returns to the right atrium. {b}Only through an atrial septal defect can any of it reach the left heart and the body.",
   [I("a", "All venous return reaches the **right atrium**"), I("b", "An **ASD** is the only way to the left heart", icon="alert")]),
 R("Take home. {a}Supracardiac is the commonest; mixed is the rarest. {answer}The mixed form occurs in about 10 percent.",
   [("a", "Supracardiac: about half")],
   "D · **Mixed form: 10 percent**"),
])
