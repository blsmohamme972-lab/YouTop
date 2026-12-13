from sb import *
from atlas import *
from parts import ecg, af, badge

wv = lambda x, y, s=1: f'<path d="M{x} {y} c{14 * s} -18 {30 * s} -14 {34 * s} 2 c{4 * s} 14 {-12 * s} 22 {-22 * s} 12 c-8 -8 -2 -18 6 -16" fill="none" stroke="#E8472A" stroke-width="6" stroke-linecap="round"/>'
WV = "".join(wv(x, y, s) for x, y, s in ((220, 380, 1), (300, 350, -1), (250, 450, 1), (330, 430, 1), (300, 490, -1), (630, 350, 1), (700, 340, -1), (660, 400, 1), (730, 390, 1)))
S = 'fill="none" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
svg = SVG("-100 40 1100 1010", heart() + conduction() + f"""
  <g id="wv">{WV}</g>
  <rect x="-80" y="930" width="1060" height="110" rx="16" fill="#FBF9F4" stroke="#BBB5A9" stroke-width="3"/>
  <path id="e1" d="{ecg(-60, 1000, 1020, 5, 44)}" {S} stroke="#2F7D5B"/><path id="e2" d="{af(-60, 1000, 1020, 13, 44)}" {S} stroke="#C4412A"/><path id="e3" d="{ecg(-60, 1000, 1020, 5, 44)}" {S} stroke="#2F7D5B"/>
  <path id="fs" d="{COND["inter"]}" fill="none" stroke="none"/>
  {lab("l-s", -80, 120, ["sinus", "rhythm"], (270, 322), "good", frm=(10, 150))}
  {lab("l-f", -80, 120, ["atrial", "fibrillation"], (222, 386), "bad", frm=(40, 160))}
  {lab("l-c", 790, 600, ["no atrial kick,", "rate 200:", "output falls"], cls="bad s", lh=30)}
  {badge("ami", -80, 240, "amiodarone")}
""")

save(126, "Postoperative atrial fibrillation", "26.1", [
 Q("The question. Two days after an uneventful coronary bypass, an 87 year old man is in atrial fibrillation at 200 beats per minute, hypotensive and reintubated. How could this have been prevented?",
   "Two days after an uneventful CABG: **atrial fibrillation** at 200 bpm, hypotension, reintubation.",
   ask="How could this have been prevented?",
   facts=["87 years old", "EF 35%", "K 4.2, Mg 2.1", "No ischemia on ECG"]),
 A("The correct answer is {reveal}B. {state}Amiodarone given postoperatively could have prevented it.",
   ["Used nasal oxygen until room air sats were above 95 percent", "Administered amiodarone postoperatively", "Prescribed only thick liquids to prevent aspiration",
    "Kept this elderly patient in the ICU longer for monitoring", "Prescribed warfarin postoperatively"], 1,
   "**Prophylactic amiodarone** after surgery prevents atrial fibrillation."),
 DIV,
 D("The commonest arrhythmia after CABG",
   "{s}After the operation the heart is in sinus rhythm: one impulse from the sinus node for every beat. {f}On the second or third day, atrial fibrillation often appears, above all in the elderly. {c}The atrial kick is lost and the rate is fast, so a weak ventricle fills poorly, and the pressure falls. {a}Amiodarone, started around the operation, lowers the incidence.",
   svg,
   [pulse("#sa", "s", times=3, scale=1.5, note="Sinus rhythm: every beat starts in the sinus node."), flow("#fs", until="f", count=1, dur=0.9, color="#F2CB5C", r=9), drw("#e1", dur=2.0), show("#l-s", at=0.3),
    hide("#e1", "f", dur=0.3), hide("#l-s", dur=0.2), show("#wv", stagger=0.08, note="Atrial fibrillation: common on day 2 to 3, especially in elderly patients."), to("#sa", opacity=0.3, dur=0.4), drw("#e2", at=0.3, dur=2.4), show("#l-f", at=0.3),
    to("#wv path", at=0.9, opacity=0.25, dur=0.2, repeat=31, yoyo=True, stagger=0.05),
    show("#l-c", "c", note="Fast and irregular, without atrial contraction: a poor ventricle loses its filling."), pulse("#lv", times=2, scale=0.94),
    show("#ami", "a", pop=True, note="Prophylactic amiodarone reduces postoperative atrial fibrillation."), hide("#wv", at=0.6, dur=0.6), hide("#e2", at=0.6, dur=0.4), hide("#l-f", at=0.6, dur=0.2), hide("#l-c", at=0.6, dur=0.2),
    to("#sa", at=0.9, opacity=1, dur=0.4), drw("#e3", at=1.0, dur=2.0), pulse("#sa", at=1.2, times=3, scale=1.5)],
   hidden=["#wv", "#l-s", "#l-f", "#l-c", "#ami"]),
 WN("{a}His oxygen and electrolytes were adequate: more oxygen would not have prevented it. {c}Thick liquids prevent aspiration, not arrhythmia. {d}A longer stay only detects it sooner. {e}Warfarin prevents stroke, not the arrhythmia itself.",
    [W("a", 0, "Oxygen was **not** the cause"), W("c", 2, "Prevents aspiration only"), W("d", 3, "Monitoring **detects**, does not prevent"), W("e", 4, "Prevents **stroke**, not AF")]),
 R("Take home. {a}Atrial fibrillation is common after bypass surgery and can collapse a weak heart. {answer}Postoperative amiodarone could have prevented it.",
   [("a", "Peak: **day 2 to 3**, in the elderly")],
   "B · **Amiodarone** postoperatively"),
])
