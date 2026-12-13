from sb import *
from atlas import *
from valves import tissue
from parts import badge

svg = SVG("60 100 1240 760", tissue("tv", 330, 420, 150) + f"""
  <circle id="endo" cx="330" cy="420" r="150" fill="none" stroke="#E8B9A8" stroke-width="16" stroke-dasharray="943" stroke-dashoffset="943" transform="rotate(-90 330 420)"/>
  <g id="tl"><rect x="620" y="560" width="560" height="26" rx="13" fill="#E9E4DA"/><text class="s" x="620" y="630">0</text><text class="s" x="980" y="630">3 months</text><path d="M1000 548 L1000 598" stroke="#8F8A80" stroke-width="4"/></g>
  <rect id="war" x="620" y="560" width="0" height="26" rx="13" fill="#2D6CB0"/>
  {badge("vka", 620, 470, "warfarin", "#2D6CB0", 200)}
  {lab("l-r", 620, 260, ["the new sewing ring and", "leaflets: thrombogenic", "until tissue covers them"], (470, 420), "bad")}
  {lab("l-s", 1020, 520, ["then stop"], cls="good")}
""")

save(7, "A tissue valve on the right", "7", [
 Q("The question. A fifty-year-old had a bioprosthetic tricuspid valve replacement for carcinoid disease. What is the preferred antithrombotic treatment afterwards?", "After a **bioprosthetic tricuspid** valve?"),
 A("The answer is {reveal}D. {state}A vitamin K antagonist for three months.", ["Dual antiplatelet for life", "NOAC for 6 months", "Single antiplatelet for life", "Vitamin K antagonist for 3 months"], 3, "**D**: warfarin, 3 months."),
 DIV,
 D("Until the ring is covered",
   "{r}The new sewing ring and leaflets are most likely to clot until the body's own tissue covers them, and clotting is more common on the slow-flowing right side. {w}So warfarin is given for about three months, {e}while tissue grows over the ring. {s}Then, without another reason, it is stopped.",
   svg,
   [show("#tv", "r", dur=0.6), show("#l-r", at=0.4),
    show("#tl", "w", dur=0.4), show("#vka", at=0.2, pop=True), to("#war", at=0.6, attr={"width": 380}, dur=2.0, note="Warfarin for three months."),
    to("#endo", "e", attr={"stroke-dashoffset": 0}, dur=2.0, note="Tissue covers the ring."),
    show("#l-s", "s", dur=0.4, note="Then stop.")],
   hidden=["#tv", "#tl", "#vka", "#l-r", "#l-s"]),
 WN("{a}Antiplatelet drugs alone, single or dual, protect a right-sided tissue valve less well in these first months. {b}And the newer oral anticoagulants are not established early after a bioprosthetic valve.",
    [W("a", "Antiplatelets for life", "**Less protection** early."), W("b", "NOAC", "**Not established** here.")]),
 R("Take home. {a}Warfarin for three months, until tissue covers the ring. {answer}D.",
   [("a", "Tissue TV: **warfarin 3 months**")],
   "D"),
])
