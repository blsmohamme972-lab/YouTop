from sb import *
from atlas import *
from parts import axes, badge

svg = SVG("0 40 1200 860", axes(140, 760, 1120, 160, "time", "survival", "ax") + f"""
  <path id="lat" d="M140 220 C340 224 540 232 700 240" fill="none" stroke="#2F7D5B" stroke-width="9" stroke-linecap="round"/>
  <path id="sym" d="M700 120 L700 780" fill="none" stroke="#8F8A80" stroke-width="4" stroke-dasharray="14 12"/>
  <text id="t-s" x="700" y="104" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#C0392B">symptoms begin</text>
  <path id="fall" d="M700 240 C780 300 840 460 880 600 C900 680 930 720 990 740" fill="none" stroke="#C0392B" stroke-width="9" stroke-linecap="round"/>
  <g id="br"><path d="M700 820 L700 840 L990 840 L990 820" fill="none" stroke="#C0392B" stroke-width="5"/><text x="845" y="880" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#C0392B">about 2-3 years</text></g>
  {badge("b-l", 200, 290, "sudden death &lt; 1% a year", "#2F7D5B")}
  {lab("l-l", 200, 420, ["No symptoms: a long, quiet", "latent period. Careful", "follow-up is reasonable"], cls="good")}
  {lab("l-f", 930, 330, ["angina, syncope,", "heart failure"], cls="bad")}
""")

save(129, "Aortic stenosis: natural history", "129", [
 Q("The question. Which statement about the natural history of aortic stenosis is correct?",
   "The **natural history** of aortic stenosis: which is correct?"),
 A("The correct answer is {reveal}B. {state}Sudden cardiac death occurs in less than one percent of patients without symptoms each year.",
   ["Average survival after symptoms is 5 years", "Sudden death: under 1% a year without symptoms", "LV systolic dysfunction is severe above 150 g/m²",
    "Heart failure is mostly from coronary disease", "Aortic regurgitation behaves the same"], 1,
   "Without symptoms, **sudden death < 1% a year**."),
 DIV,
 D("Quiet, then a cliff",
   "{l}Aortic stenosis narrows slowly. Without symptoms, patients live through a long latent period, and sudden death is under one percent a year. {s}Then symptoms begin: angina, fainting, or heart failure. {f}From that moment, without a new valve, average survival is only about two to three years.",
   svg,
   [drw("#lat", "l", dur=2.0, note="Asymptomatic: long latent period; sudden death < 1%/year."), show("#b-l", at=1.0, pop=True), show("#l-l", at=1.6),
    drw("#sym", "s", dur=0.8), show("#t-s", at=0.6), show("#l-f", at=1.0),
    drw("#fall", "f", dur=2.0, note="After symptoms: average survival 2-3 years without replacement."), show("#br", at=1.8)],
   hidden=["#t-s", "#br", "#b-l", "#l-l", "#l-f"]),
 TB("When the muscle fails", "{a}Systolic dysfunction of the left ventricle begins at a mass of about two hundred grams per square metre, {b}and it can be severe above three hundred. {c}The failure comes from the ventricle's own falling contractility, not mainly from coronary disease.",
    ["LV mass", "Systolic function"],
    [ROW(["≈ **200 g/m²**", "dysfunction begins"], "a"), ROW(["> **300 g/m²**", "can be severe"], "b"), ROW(["Cause of failure", "the ventricle's own **contractility**"], "c")]),
 WN("{a}Survival after symptoms is two to three years, not five. {e}And aortic regurgitation is different: a long latent period, and patients with few symptoms can be followed safely.",
    [W("a", "Survival 5 years after symptoms", "Only about **2-3 years**."), W("e", "AR is the same", "AR has a long latent period; it **behaves differently**.")]),
 R("Take home. {a}Once symptoms begin, survival is about two to three years. {answer}Before them, sudden death is under one percent a year.",
   [("a", "After symptoms: **2-3 years**")],
   "B · Sudden death **< 1%/year** if asymptomatic"),
])
