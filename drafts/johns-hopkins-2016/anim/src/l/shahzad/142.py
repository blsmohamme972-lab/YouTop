from sb import *
from atlas import *
from parts import vf, ecg, badge

LEAD = "M860 170 C760 50 400 20 290 66 C282 140 282 250 284 320 C290 400 320 480 340 540 C360 640 390 740 430 810"
svg = SVG("60 30 1200 1000", heart() + f"""
  <ellipse id="scar" cx="640" cy="690" rx="70" ry="50" fill="#7C3A30" opacity=".5"/>
  <g id="icd"><path d="{LEAD}" fill="none" stroke="#4E545B" stroke-width="7" stroke-linecap="round"/>
    <rect x="820" y="130" width="130" height="108" rx="30" fill="#B8C2CC" stroke="#4E545B" stroke-width="5"/><text x="885" y="196" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#25282D">ICD</text></g>
  <path id="vf" d="{vf(120, 930, 520, 14)}" fill="none" stroke="#C0392B" stroke-width="5"/>
  <path id="zap" d="M690 880 L660 930 L700 930 L670 990" fill="none" stroke="#E6B94F" stroke-width="10" stroke-linejoin="round"/>
  <path id="sr" d="{ecg(730, 930, 480, 4)}" fill="none" stroke="#2F7D5B" stroke-width="5"/>
  {lab("l-m", 960, 440, ["an old infarct,", "EF 30% or less;", "no arrhythmia", "testing needed"], (640, 690), "bad", frm=(954, 434))}
  {lab("l-s", 960, 440, ["fibrillation:", "the device shocks,", "the rhythm returns"], cls="good")}
""")

PEOPLE = "".join(person(x, 620, f"p{i}", "ven" if i < 3 else "neu", 230) for i, x in enumerate((200, 360, 520, 760, 920)))
BAD = "".join(f'<g id="i{i}"><rect x="{x - 40}" y="300" width="80" height="44" rx="14" fill="#2F7D5B"/><text x="{x}" y="332" text-anchor="middle" style="font-size:24px;font-weight:700;fill:#FBF9F4">ICD</text></g>' for i, x in enumerate((200, 360, 520)))
svg2 = SVG("60 120 1060 720", PEOPLE + BAD + f"""
  <path d="M640 330 L640 640" stroke="#8F8A80" stroke-width="4" stroke-dasharray="12 10"/>
  <text id="t-r" x="640" y="300" text-anchor="middle" style="font-size:40px;font-weight:700;fill:#25282D">3 : 2</text>
  <text class="s" x="360" y="690" text-anchor="middle">defibrillator</text><text class="s" x="840" y="690" text-anchor="middle">medical therapy</text>
  {badge("b-d", 330, 200, "death from any cause: about 30% lower", "#2F7D5B")}
""")

save(142, "MADIT-II", "142", [
 Q("The question. Which statement about the MADIT-II defibrillator trial is correct?",
   "In the **MADIT-II** trial, which is correct?", facts=["Prior myocardial infarction", "Advanced LV dysfunction"]),
 A("The correct answer is {reveal}C. {state}The effect of the defibrillator on survival was similar across subgroups of age, sex, ejection fraction, heart failure class and QRS width.",
   ["EP testing was mandatory", "Randomised 1 to 1", "The benefit was similar in every subgroup", "No effect on death from any cause", "Recommended for EF ≥ 30%"], 2,
   "The benefit was **similar in every subgroup**."),
 DIV,
 D("A shock in time",
   "{m}The patients had an old infarct and an ejection fraction of thirty percent or less. No arrhythmia, and no electrophysiological test, was needed to enter. {i}Some received a defibrillator. {s}If the ventricles fibrillate, it shocks them back into rhythm.",
   svg,
   [show("#scar", "m", opacity=0.5, dur=0.8, note="Prior MI, EF ≤ 30%; no EP testing (unlike MADIT-I)."), show("#l-m", at=0.3),
    show("#icd", "i", dur=0.8), drw("#icd path", at=0.2, dur=1.4),
    drw("#vf", "s", dur=1.4, note="The ICD terminates ventricular fibrillation."), show("#zap", at=1.4, pop=True), drw("#sr", at=1.8, dur=1.2), hide("#l-m", at=0.2, dur=0.2), show("#l-s", at=0.4)],
   hidden=["#scar", "#icd", "#zap", "#l-m", "#l-s"]),
 D("Three to two, and fewer deaths",
   "{r}They were randomised three to two, not one to one: three to a defibrillator for every two on medical therapy. {d}The trial stopped early: the defibrillator cut death from any cause by about thirty percent.",
   svg2,
   [show("#i0", "r", pop=True), show("#i1", at=0.3, pop=True), show("#i2", at=0.6, pop=True), show("#t-r", at=1.0, pop=True, note="Randomised 3:2, ICD vs conventional therapy."),
    show("#b-d", "d", pop=True, note="Stopped early: all-cause death about 30% lower.")],
   hidden=["#i0", "#i1", "#i2", "#t-r", "#b-d"]),
 TB("The same in every group", "{a}And the benefit was similar whatever the age, sex, ejection fraction, heart failure class or Q R S width.",
    ["Subgroup by", "Effect on survival"],
    [ROW(["Age · sex", "similar"], "a"), ROW(["Ejection fraction · NYHA class", "similar"], "a"), ROW(["QRS interval", "similar"], "a", hi=True)]),
 R("Take home. {a}Prior infarct, ejection fraction thirty or less, randomised three to two, thirty percent fewer deaths. {answer}The benefit held in every subgroup.",
   [("a", "EF ≤ 30% · 3:2 · deaths **↓ ≈30%**")],
   "C · **Similar benefit** in all subgroups"),
])
