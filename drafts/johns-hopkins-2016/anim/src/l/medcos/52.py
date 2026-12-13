from sb import *
from atlas import *
from parts import badge

TOR = "M330 120 C270 200 236 360 246 560 C256 720 300 840 340 900 L660 900 C700 840 744 720 754 560 C764 360 730 200 670 120 Z"
svg = SVG("120 60 1160 880", f"""
  <path d="{TOR}" fill="#F4E1D2" stroke="#C08A7F" stroke-width="5"/>
  <path d="M440 120 C430 90 430 70 440 60 L560 60 C570 70 570 90 560 120" fill="#F4E1D2" stroke="#C08A7F" stroke-width="5"/>
  <path d="M500 210 L500 600" stroke="#8C7A46" stroke-width="10" stroke-dasharray="4 12" stroke-linecap="round"/>
  <g id="inf"><ellipse cx="500" cy="420" rx="70" ry="210" fill="#C0392B" opacity=".25"/><ellipse cx="500" cy="420" rx="40" ry="170" fill="#C0392B" opacity=".25"/></g>
  <g id="fl"><path d="M500 220 C420 300 420 540 500 600 C580 540 580 300 500 220 Z" fill="#E7A193" stroke="#A9574A" stroke-width="4"/><path d="M430 280 C460 380 460 480 430 560" fill="none" stroke="#A9574A" stroke-width="3"/></g>
  {lab("l-i", 790, 200, ["infection spreads", "behind the sternum:", "mediastinitis"], (540, 420), "bad")}
  {lab("l-t", 790, 520, ["debride, drain,", "close with a muscle", "flap"], (520, 420), "good")}
  {lab("b-r", 790, 740, ["risk: diabetes, obesity,", "both mammaries, re-", "operation for bleeding"], cls="hl")}
""")

save(52, "Mediastinitis", "52", [
 Q("The question. Sternal wound infections spreading to the mediastinum carry what mortality?", "**Mediastinitis** after sternotomy: mortality?"),
 A("The answer is {reveal}D. {state}Less than fifteen percent.", ["60%", "30%", "25%", "Less than 15%"], 3, "**Less than 15%**."),
 DIV,
 D("Behind the sternum",
   "{i}In about one or two patients in a hundred, infection spreads from the sternal wound into the mediastinum. {t}With early debridement, drainage, and a muscle flap to close it, most survive. {r}Diabetes, obesity, harvesting both mammary arteries, and reoperation for bleeding raise the risk.",
   svg,
   [show("#inf", "i", dur=1.0, note="Deep sternal wound infection: mediastinitis."), pulse("#inf", at=1.0, times=2, scale=1.04), show("#l-i", at=0.5),
    hide("#inf", "t", dur=0.8), show("#fl", at=0.5, dur=1.0, note="Debridement, drainage, flap closure."), show("#l-t", at=0.8),
    show("#b-r", "r", pop=True, note="Risk factors.")],
   hidden=["#inf", "#fl", "#l-i", "#l-t", "#b-r"]),
 NUM("Most survive",
   "{n}In the series this book relies on, the mortality of mediastinitis was under fifteen percent. It remains a serious complication, with a long stay in hospital, so prevention matters: careful sterile technique, good glucose control, and a well-closed sternum.",
   "n", "15", "%", "<", "mortality of mediastinitis", "with early, aggressive treatment"),
 R("Take home. {a}Debride, drain, and cover. {answer}Mortality under fifteen percent.",
   [("a", "Rare, serious, **mostly survived**")],
   "D · **< 15%**"),
])
