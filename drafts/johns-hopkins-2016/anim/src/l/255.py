from sb import *
import random
random.seed(4)
bugs = "".join(f'<circle class="accent bug" style="stroke-width:2" cx="{324 + random.uniform(-36, 36):.0f}" cy="{664 + random.uniform(-30, 30):.0f}" r="9"/>' for _ in range(12))
svg = SVG("0 0 900 900", f"""
  <path class="panel" d="M280 40 C280 10 620 10 620 40 L720 160 L700 880 L200 880 L180 160 Z"/>
  <path class="muscle" d="M450 250 C390 240 340 280 350 340 C360 410 440 450 480 470 C540 430 590 370 580 310 C570 260 510 240 450 250 Z"/>
  <path class="graft" style="stroke-width:12" d="M470 520 C380 500 320 380 360 290"/>
  <circle class="metal" cx="500" cy="510" r="42"/><path class="line" d="M500 482 L500 538 M472 510 L528 510"/>
  <path id="dl" class="ln-neutral" style="stroke:#3A3D42" stroke-width="9" stroke-linecap="round" d="M324 664 C370 620 420 570 466 536"/>
  <path class="ln-neutral" style="stroke:#3A3D42" stroke-width="9" stroke-linecap="round" d="M324 664 C250 720 190 720 120 700"/>
  <rect class="neutral" x="30" y="650" width="100" height="120" rx="14"/><text class="s" x="80" y="806" text-anchor="middle">controller</text>
  <path id="track" fill="none" stroke="none" d="M324 664 C370 620 420 570 466 536"/>
  {bugs}
  <g id="l-exit"><circle class="dot" cx="324" cy="664" r="6"/><path class="lead" d="M324 664 L420 760"/><text class="bad" x="428" y="772">Driveline exit:</text><text class="bad" x="428" y="810">most infections</text></g>
  <circle id="pocket" class="ln-accent" stroke-width="7" stroke-dasharray="10 8" cx="500" cy="510" r="64"/>
  <g id="l-pocket"><path class="lead" d="M560 530 L640 590"/><text class="bad" x="560" y="626">pump pocket</text></g>
  <circle id="blood" class="ln-accent" stroke-width="7" stroke-dasharray="10 8" cx="466" cy="350" r="140"/>
  <g id="l-blood"><text class="bad" x="466" y="186" text-anchor="middle">bloodstream: rarer, graver</text></g>
  <g id="shield"><circle class="sysB" cx="324" cy="664" r="50"/><path class="line" style="stroke:#FBF9F4; stroke-width:8" d="M300 664 L318 684 L350 646"/></g>
""")

save(255, "Mechanical circulatory support", "51.5", [
 Q("The question. Which statement is correct about device-specific complications of mechanical circulatory support?",
   "Which is correct regarding **device-specific complications** of mechanical circulatory support?"),
 A("The correct answer is {reveal}D: overall infection rates are about 30 percent. {state}About one patient in three has an infection, and most start at the driveline.",
   ["Transfusion is required in less than 50 percent of patients", "Suppressive long-term antibiotics are necessary to reduce infection",
    "Thromboembolism is the most common complication", "Overall infection rates are about 30 percent", "Postimplant organ failure occurs in less than 10 percent"], 3,
   "Overall **infection** rates with mechanical support are about **30 percent**."),
 DIV,
 D("The way in",
   "{e}The driveline breaks the skin, and it is there for good. Most infections start at its exit. {t}From there, bacteria can track along the line {p}to the pump pocket, {b}and, less often but more gravely, into the blood. {c}Careful dressing and a line held still prevent most of them. Long-term antibiotics are not routine.",
   svg,
   [show(".bug", "e", stagger=0.05, note="The exit site: a permanent break in the skin."), show("#l-exit", at=0.3),
    flow("#track", "t", until="c", count=5, dur=2.2, color="#E8472A", r=9), hide("#l-exit", dur=0.3),
    drw("#pocket", "p", dur=0.7, note="Pocket infection: harder to clear."), show("#l-pocket", at=0.3),
    drw("#blood", "b", dur=0.9, note="Bloodstream and pump infection: the most serious."), show("#l-blood", at=0.4),
    hide("#pocket", "c", dur=0.3), hide("#blood", dur=0.3), hide("#l-pocket", dur=0.3), hide("#l-blood", dur=0.3),
    to(".bug", opacity=0, scale=0.2, transformOrigin="50% 50%", dur=0.6, stagger=0.03), show("#shield", at=0.5, pop=True, note="Driveline care, not suppressive antibiotics.")]),
 TB("The other options",
    "{a}Bleeding, not thromboembolism, is the commonest complication, {b}and most patients need transfusion. {c}Organ failure after implantation is not rare.",
    ["Complication", "How often"],
    [ROW(["Bleeding", "The most common; most are transfused"], "a", False), ROW(["Infection", "{-About 30 percent-}"], None, True),
     ROW(["Thromboembolism, stroke", "Less common than bleeding"], "b"), ROW(["Organ failure after implant", "Not rare: more than 10 percent"], "c")]),
 R("Take home. {a}Bleeding is the commonest, infection follows the driveline. {answer}Infection: about 30 percent overall.",
   [("a", "**Bleeding** is commonest; **infection** follows the driveline")],
   "D · Infection rates of about **30 percent**"),
])
