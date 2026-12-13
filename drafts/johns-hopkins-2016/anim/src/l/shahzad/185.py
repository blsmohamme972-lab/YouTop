from sb import *
from atlas import *
from parts import LIMA, SVG_RCA, badge

G3 = "M452 300 C560 330 660 470 704 650"
svg = SVG("-200 0 1440 960", ext() + f"""
  <g id="pump"><rect x="-180" y="560" width="200" height="160" rx="20" fill="#DDD8CF" stroke="#6A665E" stroke-width="5"/>
    <circle cx="-120" cy="640" r="40" fill="#FBF9F4" stroke="#6A665E" stroke-width="5"/><circle cx="-30" cy="640" r="26" fill="#C0392B"/>
    <path d="M20 600 C140 520 260 380 430 250" fill="none" stroke="#C0392B" stroke-width="10"/><path d="M20 690 C120 690 220 640 300 580" fill="none" stroke="#3F4D94" stroke-width="10"/>
    <text class="s" x="-80" y="760" text-anchor="middle">heart-lung machine</text></g>
  <g id="stab"><path d="M840 360 C780 440 720 520 690 580" fill="none" stroke="#4E545B" stroke-width="12" stroke-linecap="round"/><path d="M640 600 L690 580 L740 600" fill="none" stroke="#4E545B" stroke-width="12" stroke-linecap="round"/></g>
  <g id="gr">{tube(LIMA, 12, "art", cap="round")}{tube(SVG_RCA, 14, "ven", cap="round")}{tube(G3, 14, "ven", cap="round")}</g>
  {badge("b3", 960, 160, "median: 3 grafts", "#2F7D5B")}
  {lab("l-o", 960, 300, ["on pump: the heart", "is stopped, the", "machine takes over"], cls="hl")}
  {lab("l-f", 960, 300, ["off pump: grafts sewn", "on the beating heart,", "held still locally"], cls="good")}
""")

save(185, "ART: on-pump or off-pump", "185", [
 Q("The question. Which statement about the Arterial Revascularisation Trial is correct?",
   "**ART** trial: which is correct?"),
 A("The correct answer is {reveal}D. {state}A similar average number of grafts was performed on and off pump.",
   ["30-day mortality fell off pump", "More strokes at 1 year on pump", "More balloon pump and renal support on pump",
    "A similar number of grafts on and off pump", "Significantly more repeat revascularisation off pump"], 3,
   "A **similar number of grafts**."),
 DIV,
 D("Three grafts either way",
   "{o}On pump, the heart is stopped and the heart-lung machine takes over. {f}Off pump, the grafts are sewn onto the beating heart. Forty-one percent of ART's operations were off pump. {g}Either way, a median of three grafts was performed.",
   svg,
   [show("#pump", "o", dur=0.8, note="On pump: cardioplegic arrest, cardiopulmonary bypass."), show("#l-o", at=0.4),
    hide("#pump", "f", dur=0.5), show("#stab", at=0.4, dur=0.6, note="Off pump (41%): grafting on the beating heart."), pulse("#vent", at=0.8, times=4, scale=1.03), hide("#l-o", dur=0.2), show("#l-f", at=0.3),
    drw("#gr path", "g", dur=1.6, stagger=0.4, note="Median 3 grafts in both groups."), show("#b3", at=1.6, pop=True)],
   hidden=["#pump", "#stab", "#b3", "#l-o", "#l-f"]),
 TB("Off pump, at one year", "{a}Off pump was twenty to thirty minutes shorter, with less ventilation and less bleeding. {b}Death, stroke and infarction were low and alike, and so was the need for a balloon pump or renal support. {c}Repeat procedures were only marginally higher off pump.",
    ["Off pump vs on pump", "Result"],
    [ROW(["Time · ventilation · blood loss", "**less** off pump"], "a"), ROW(["Death · stroke · MI · IABP · renal support", "**no difference**"], "b", hi=True),
     ROW(["Repeat revascularisation", "only **marginally** higher"], "c")]),
 P("Read it with care", "{a}The pump figures are observational: ART randomised the mammaries, not the pump. {b}At ten years, survival was the same with one or two.",
   [I("a", "Pump data: **observational**", tone="hl"), I("b", "10 years: BIMA = SIMA survival (ITT)")]),
 R("Take home. {a}Off pump was quicker, with less bleeding, and no worse in death or stroke. {answer}And the number of grafts was the same.",
   [("a", "Off pump: **shorter**, less bleeding")],
   "D · **Similar number** of grafts"),
])
