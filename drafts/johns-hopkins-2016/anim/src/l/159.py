from sb import *
from atlas import *
from parts import badge

AX = 910
svg = SVG("-130 30 1090 970", ext() + f"""
  <path id="back" d="M470 470 C500 520 540 600 560 700" fill="none" stroke="none"/>
  <path d="M-100 {AX + 40} L940 {AX + 40}" stroke="#767D86" stroke-width="5"/>
  {"".join(f'<path d="M{-100 + i * 260} {AX + 28} L{-100 + i * 260} {AX + 52}" stroke="#767D86" stroke-width="5"/>' for i in range(5))}
  <text class="s" x="-100" y="{AX + 10}">years</text>
  <g id="mk"><circle cx="-100" cy="{AX + 40}" r="16" fill="#C98A1B" stroke="#7A5210" stroke-width="4"/></g>
  {badge("b-0", -112, 110, "no symptoms", "#2F7D5B")}{badge("b-1", -112, 180, "fatigue", "#C98A1B")}{badge("b-2", -112, 250, "heart failure", "#B4452F")}
  {lab("l-l", 790, 130, ["the leak"], (470, 470), "bad", frm=(800, 150))}
  {lab("l-d", 790, 760, ["the ventricle", "slowly dilates"], cls="hl", lh=34)}
""")
G = dict(svgOrigin="540 700", ease="none")
save(159, "Aortic valve disease", "32.4", [
 Q("The question. Which is true regarding clinical presentation of aortic valve disease?",
   "Which is true regarding the **clinical presentation** of aortic valve disease?"),
 A("The correct answer is {reveal}E. {state}Aortic insufficiency has an insidious onset, with the gradual development of congestive heart failure and fatigue.",
   ["Bicuspid stenosis usually presents in the seventh decade", "Syncope is the most common first symptom of severe stenosis", "Stenosis with angina has a worse prognosis than with heart failure",
    "Severe insufficiency is prone to sudden cardiac death", "Insufficiency: insidious onset, gradual heart failure and fatigue"], 4,
   "Aortic insufficiency creeps in: **fatigue**, then **heart failure**."),
 DIV,
 D("A slow leak",
   "{l}A leaking aortic valve lets blood fall back into the ventricle. {y}For years the ventricle copes by growing larger, and the patient feels nothing. {f}Then, little by little, comes fatigue, {h}and at last heart failure. The onset is insidious. {s}Sudden death is rare.",
   svg,
   [flow("#back", "l", until="f", count=4, dur=1.4, color="#C0392B", r=8, note="Aortic insufficiency: a volume load on the left ventricle."), show("#l-l", at=0.2),
    to("#mk", "y", x=400, dur=3.0, ease="none", note="Years without symptoms while the ventricle dilates."), to("#vent", scale=1.04, **G, dur=3.0), show("#b-0", pop=True), show("#l-d", at=1.0),
    to("#mk", "f", x=700, dur=2.0, ease="none", note="Fatigue develops gradually."), to("#vent", scale=1.07, **G, dur=2.0), show("#b-1", at=0.3, pop=True),
    to("#mk", "h", x=980, dur=2.0, ease="none", note="Then congestive heart failure."), to("#vent", scale=1.10, **G, dur=2.0), show("#b-2", at=0.3, pop=True),
    pulse("#b-2", "s", times=1, scale=1.05, note="Sudden death is rare in aortic insufficiency.")],
   hidden=["#b-0", "#b-1", "#b-2", "#l-l", "#l-d"]),
 TB("Stenosis is different",
    "{a}In severe stenosis, the clock starts with the symptoms. With angina, about 5 years. {b}With syncope, 3. {c}With heart failure, 2: the worst outlook. {d}Its commonest first symptom is breathlessness on exertion.",
    ["Symptom of stenosis", "Average survival"],
    [ROW(["Angina", "5 years"], "a"), ROW(["Syncope", "3 years"], "b"), ROW(["Heart failure", "2 years"], "c", True), ROW(["First symptom", "Exertional dyspnea"], "d")]),
 R("Take home. {a}Stenosis announces itself; insufficiency does not. {answer}Aortic insufficiency has an insidious onset, with gradual fatigue and heart failure.",
   [("a", "Insufficiency: **years of silence**")],
   "E · **Insidious onset: fatigue, heart failure**"),
])
