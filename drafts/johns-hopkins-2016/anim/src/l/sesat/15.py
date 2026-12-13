from sb import *
from atlas import *
from valves import mech
from parts import badge

svg = SVG("60 80 1300 820", mech("mv", 330, 420, 150) + f"""
  <path id="clot" d="M250 350 C300 320 360 330 390 380 C400 420 350 440 300 420 C260 410 240 380 250 350 Z" fill="#6E1F1A" opacity=".85"/>
  <g id="inr"><rect x="660" y="560" width="560" height="30" rx="15" fill="#E9E4DA"/><rect x="840" y="560" width="200" height="30" fill="#2F7D5B" fill-opacity=".35"/><text class="s" x="660" y="640">INR</text><text class="s" x="840" y="640">therapeutic</text></g>
  <circle id="dot" cx="940" cy="575" r="20" fill="#2D6CB0"/>
  {badge("b1", 660, 220, "pressure and gauze", "#2F7D5B", 340)}
  {badge("b2", 660, 290, "sutures", "#2F7D5B", 340)}
  {badge("b3", 660, 360, "tranexamic mouthwash", "#2F7D5B", 340)}
  {lab("l-c", 60, 700, ["stopping warfarin: valve", "thrombosis and stroke"], (300, 400), "bad")}
""")

save(15, "Teeth out, warfarin on", "15", [
 Q("The question. A seventy-year-old with a mechanical aortic valve on warfarin needs dental extractions. What is the best advice about his warfarin?", "Dental extraction with a **mechanical valve**?"),
 A("The answer is {reveal}A. {state}Continue it, with a therapeutic INR.", ["Continue, therapeutic INR", "Switch to a NOAC", "Switch to LMWH 5 days before", "Stop without bridging"], 0, "**A**."),
 DIV,
 D("Weigh the two risks",
   "{c}Stopping warfarin, even briefly, exposes a mechanical valve to thrombosis and stroke. {i}So warfarin continues, with the INR in the therapeutic range. {l}Bleeding after an extraction is minor, and is controlled locally: pressure and gauze, sutures, and a tranexamic acid mouthwash.",
   svg,
   [show("#clot", "c", dur=0.8, note="Off warfarin: valve thrombosis."), show("#l-c", at=0.5), hide("#clot", at=2.2, dur=0.5),
    show("#inr", "i", dur=0.4), show("#dot", at=0.4, pop=True, note="Keep the INR therapeutic."),
    show("#b1", "l", pop=True), show("#b2", at=0.6, pop=True), show("#b3", at=1.2, pop=True, note="Local measures for bleeding.")],
   hidden=["#clot", "#inr", "#dot", "#b1", "#b2", "#b3", "#l-c"]),
 WN("{d}Stopping without a bridge exposes the valve. {c}Heparin bridging is not needed for so minor a procedure. {b}And the newer oral anticoagulants are contraindicated with mechanical valves.",
    [W("d", "Stop without bridging", "Valve **thrombosis**."), W("c", "LMWH bridge", "**Not needed** for teeth."), W("b", "NOAC", "**Contraindicated** with mechanical valves.")]),
 R("Take home. {a}Minor oozing beats a clotted valve: keep the warfarin. {answer}A.",
   [("a", "Dental work: **continue warfarin**")],
   "A"),
])
