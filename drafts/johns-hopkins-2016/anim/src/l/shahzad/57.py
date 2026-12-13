from sb import *
from atlas import *
from parts import clock

svg = SVG("-200 30 1180 960", ext() + f"""
  <g id="knife"><path d="M120 980 L410 720" stroke="#767D86" stroke-width="14" stroke-linecap="round"/><path d="M60 1040 L140 962" stroke="#4E545B" stroke-width="26" stroke-linecap="round"/></g>
  <path id="lac" d="M420 690 L470 720" stroke="#6E1D16" stroke-width="10" stroke-linecap="round"/>
  <g id="sut"><rect x="398" y="660" width="34" height="16" rx="5" fill="#FBF9F4" stroke="#8F8A80" stroke-width="3"/><rect x="456" y="736" width="34" height="16" rx="5" fill="#FBF9F4" stroke="#8F8A80" stroke-width="3"/>
   <path d="M415 676 C400 720 450 750 473 736" fill="none" stroke="#25282D" stroke-width="4"/></g>
  {clock(-80, 500, 90, "", 18, "clk")}
  {lab("l-v", -180, 120, ["Under the front:", "mostly ventricle,", "the right above all"], cls="bad")}
  {lab("l-r", -180, 120, ["Ventricle: 2-0 or 3-0", "pledgeted mattress", "sutures, interrupted"], cls="good")}
  {lab("l-o", -180, 640, ["inflow occlusion:", "under 3 minutes"], cls="hl", lh=34)}
""")

save(57, "Cardiac trauma", "57", [
 Q("The question. A man is stabbed beside the lower sternum. He is hypotensive, tachycardic, with raised neck veins. Which statement is correct?",
   "A stab wound beside the lower sternum, BP 50, raised JVP. Which is correct?", facts=["Stab wound left of the lower sternum", "BP 50, HR 130", "Raised JVP"]),
 A("The correct answer is {reveal}D. {state}Ventricular injuries are more common than atrial injuries.",
   ["Pericardiocentesis is a reliable diagnostic tool", "Repair a ventricular laceration with continuous 4-0 prolene", "Inflow occlusion for up to 10 minutes helps repair without bypass",
    "Ventricular injuries are more common than atrial injuries", "Repairs near coronaries inevitably compromise their flow"], 3,
   "The **ventricles** are injured more often than the atria."),
 DIV,
 D("What the blade finds",
   "{v}Most of the heart's front is ventricle, the right ventricle above all. So a blade beside the lower sternum usually finds a ventricle, not an atrium. {r}A ventricular wound is closed with interrupted, pledgeted mattress sutures, two-0 or three-0. Near a coronary artery, they pass deep beneath it. {o}If the ventricle is too full, the venae cavae can be clamped, but for under three minutes.",
   svg,
   [show("#knife", "v", dur=0.4, note="Anterior chest: the right ventricle is most exposed."), to("#knife", at=0.4, x=30, y=-26, dur=0.6), show("#lac", at=0.9, dur=0.3), show("#l-v", at=0.6),
    show("#sut", "r", pop=True, note="Ventricle: 2-0/3-0 interrupted pledgeted mattress sutures; atrium: continuous 4-0."), hide("#knife", dur=0.4), hide("#l-v", dur=0.2), show("#l-r", at=0.4),
    show("#clk", "o", pop=True, note="Inflow occlusion by caval clamping: less than three minutes."), show("#l-o", at=0.4)],
   hidden=["#knife", "#lac", "#sut", "#clk", "#l-v", "#l-r", "#l-o"]),
 WN("Why not the others? {a}Pericardiocentesis is not reliable for diagnosis. {b}Continuous four-0 is for the atrium. {c}Inflow occlusion is safe for under three minutes. {e}And sutures passed beneath a coronary spare its flow.",
    [W("a", "A · pericardiocentesis reliable", "**not** reliable"), W("b", "B · continuous 4-0", "the **atrium**'s suture"), W("c", "C · 10 minutes", "under **3**"), W("e", "E · coronary always lost", "pass **beneath** it")]),
 R("Take home. {a}The front of the heart is ventricle. {answer}Ventricular injuries are more common than atrial injuries.",
   [("a", "Stab wound: usually the **ventricle**")],
   "D · **Ventricles more than atria**"),
])
