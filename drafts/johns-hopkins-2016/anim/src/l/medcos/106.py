from sb import *
from atlas import *

LEGS = "M300 160 C420 140 580 140 700 160 L720 300 C700 330 640 330 620 300 L600 880 L520 880 L500 330 L480 880 L400 880 L380 300 C360 330 300 330 280 300 Z"
svg = SVG("60 80 1220 860", f"""
  <path d="{LEGS}" fill="#F0C9B0" stroke="#B0805E" stroke-width="5"/>
  {tube("M440 120 L440 300 C436 500 440 700 440 870", 22, "art", "art")}
  <path id="cath" d="M300 330 C360 320 420 310 440 300 L440 60" fill="none" stroke="#565A61" stroke-width="9" stroke-linecap="round"/>
  <path id="pale" d="M402 400 L480 400 L480 880 L400 880 Z" fill="#C9D3EC" opacity="0"/>
  {lab("l-c", 760, 260, ["the catheter in the femoral", "or iliac artery narrows", "the flow to the leg"], (440, 320), "bad")}
  {lab("l-p", 760, 520, ["the leg below turns", "pale, cold, pulseless"], (460, 700), "bad")}
  {lab("l-r", 760, 760, ["more often in women,", "diabetics, and vascular", "disease"], cls="")}
""")

save(106, "The balloon pump's commonest complication", "106", [
 Q("The question. What is the most frequent complication of intra-aortic balloon counterpulsation?", "Commonest **IABP** complication?"),
 A("The answer is {reveal}B. {state}Limb ischaemia.", ["Stroke", "Limb ischaemia", "Arrhythmias", "Aortic thrombosis"], 1, "**Limb ischaemia**."),
 DIV,
 D("The leg pays",
   "{c}The balloon catheter is passed up through the femoral artery. It can obstruct the femoral or iliac artery, {p}and the leg below becomes ischaemic: pale, cold and pulseless. {r}The risk is higher in women, in diabetics, and in patients with peripheral vascular disease.",
   svg,
   [drw("#cath", "c", dur=1.2, note="Femoral insertion of the balloon catheter."), show("#l-c", at=0.6),
    to("#pale", "p", attr={"opacity": 0.85}, dur=1.4, note="Ischaemia of the cannulated limb."), show("#l-p", at=0.6),
    show("#l-r", "r", at=0.2, note="Higher risk: women, diabetes, PVD.")],
   hidden=["#cath", "#l-c", "#l-p", "#l-r"]),
 P("Watch and act",
   "{p}After insertion, the pulses and the colour of the leg are checked often. {r}If the leg becomes ischaemic, the balloon is moved to the other side, or removed, and the artery repaired if needed.",
   [I("p", "Check pulses and colour", "every hour", "good"), I("r", "Ischaemic leg", "move or remove the balloon", "bad")]),
 WN("{a}Stroke, arrhythmias and aortic thrombosis are much less common than leg ischaemia.",
    [W("a", "Stroke, arrhythmia, aortic thrombosis", "Much **less** common.")]),
 R("Take home. {a}Check the leg below the catheter. {answer}Limb ischaemia.",
   [("a", "IABP: watch the **leg**")],
   "B · **Limb ischaemia**"),
])
