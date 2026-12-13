from sb import *
from atlas import *
from valves import mech

X = lambda d: 220 + (d + 6) * 140   # day -6 .. +1
svg = SVG("60 100 1220 780", mech("mv1", 200, 260, 80) + f"""
  <path d="M{X(-6)} 640 L{X(1)} 640" stroke="#8F8A80" stroke-width="4"/>
  {"".join(f'<path d="M{X(d)} 628 L{X(d)} 652" stroke="#8F8A80" stroke-width="4"/><text class="s" x="{X(d)}" y="690" text-anchor="middle">{d if d else "op"}</text>' for d in range(-6, 2))}
  <g id="wf"><rect x="{X(-6)}" y="440" width="{X(-5) - X(-6)}" height="56" rx="12" fill="#C0392B"/><text x="{X(-6) + 10}" y="478" style="fill:#FBF9F4;font-size:26px;font-weight:700">warfarin</text></g>
  <path id="inr" d="M{X(-5)} 420 C{X(-4)} 430 {X(-3)} 520 {X(-2)} 540" fill="none" stroke="#C0392B" stroke-width="6" stroke-dasharray="12 8"/>
  <g id="hp"><rect x="{X(-2)}" y="540" width="{X(-0.25) - X(-2)}" height="56" rx="12" fill="#2D6CB0"/><text x="{X(-2) + 10}" y="578" style="fill:#FBF9F4;font-size:26px;font-weight:700">IV heparin</text></g>
  <g id="op"><path d="M{X(0)} 360 L{X(0)} 620" stroke="#2F7D5B" stroke-width="8"/><text class="good" x="{X(0)}" y="340" text-anchor="middle">operation</text></g>
  {lab("l-v", 330, 200, ["a mechanical valve:", "no gap in anticoagulation"], cls="bad")}
""")

save(98, "Warfarin before elective surgery", "98", [
 Q("The question. A seventy-two-year-old with a mechanical valve on warfarin needs an elective colon resection. What is the right plan?", "**Mechanical valve** on warfarin, elective surgery: the plan?"),
 A("The answer is {reveal}D. {state}Stop warfarin five days before, and start intravenous heparin as the prothrombin time normalizes.",
   ["Stop warfarin on the day", "Stop on the day, give FFP", "Stop 5 days before, nothing else", "Stop 5 days before, bridge with IV heparin", "Stop 2 days before, high-dose aspirin"], 3,
   "**Stop 5 days before**, bridge with **heparin**."),
 DIV,
 D("A bridge with no gap",
   "{v}A mechanical valve must not go without anticoagulation: a few days can cause valve thrombosis or embolism. {w}So warfarin is stopped about five days before the operation. {h}As the prothrombin time returns to normal, intravenous heparin takes over, {o}and is stopped only a few hours before surgery.",
   svg,
   [show("#mv1", "v", pop=True), show("#l-v", at=0.4),
    show("#wf", "w", dur=0.6, note="Warfarin stopped 5 days before."), drw("#inr", at=0.6, dur=1.4),
    show("#hp", "h", dur=0.8, note="IV heparin as the PT normalizes."),
    show("#op", "o", dur=0.6, note="Heparin stopped hours before the operation.")],
   hidden=["#mv1", "#wf", "#inr", "#hp", "#op", "#l-v"]),
 WN("{a}Stopping on the day leaves the patient anticoagulated, and plasma reverses it only briefly. {c}Stopping with no cover, {e}or with aspirin instead, leaves the valve unprotected.",
    [W("a", "Stop on the day, or FFP", "Still **anticoagulated**; FFP brief."), W("c", "No cover", "Valve **unprotected**."), W("e", "Aspirin", "**Not** enough.")]),
 R("Take home. {a}Five days off warfarin, heparin across the gap. {answer}D.",
   [("a", "**Bridge** with IV heparin")],
   "D · **Heparin bridge**"),
])
