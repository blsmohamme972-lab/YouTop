from sb import *
from atlas import *
from parts import ecg, lv_long, LVN

svg = SVG("100 40 1240 960", lv_long(LVN) + f"""
  <path id="fast" d="{ecg(760, 820, 480, 8)}" fill="none" stroke="#C0392B" stroke-width="4"/>
  <path id="slow" d="{ecg(760, 900, 480, 4)}" fill="none" stroke="#2F7D5B" stroke-width="4"/>
  <g id="g1">{gauge("od", 900, 220, 100, 420, "#C0392B", "O2 demand", 0.8)}</g>
  {lab("l-b", 1040, 300, ["beta-blocker: slower,", "softer beats"], cls="good")}
  {lab("l-c", 1040, 500, ["calcium blocker: also", "less contractility"], cls="good")}
""")

save(134, "Drugs for coronary disease", "134", [
 Q("The question. In the medical management of coronary artery disease, which statements are true?", "**Coronary disease drugs**: which are true?"),
 A("The answers are {reveal}B and C. {state}Beta-blockers cut oxygen demand, and calcium blockers reduce contractility.",
   ["Nitroglycerin: mainly arterioles", "Beta-blockers cut O2 demand", "Calcium blockers reduce contractility", "No calcium blockers in vasospasm"], [1, 2], "**B** and **C**."),
 DIV,
 D("Less work, less oxygen",
   "{b}Heart rate and the force of contraction set how much oxygen the muscle needs. A beta-blocker slows the heart and softens each beat, so the demand falls. {c}Calcium channel blockers, especially verapamil and diltiazem, also reduce the force of contraction.",
   svg,
   [show("#g1", "b", dur=0.3), drw("#fast", at=0.2, dur=1.0), drw("#slow", at=1.2, dur=1.4, note="Beta-blockade: slower rate, less contractility."),
    to("#odf", at=1.4, attr=gset(220, 420, 0.45), dur=1.2), to("#lc", at=1.4, scale=0.95, svgOrigin="450 500", dur=0.9, repeat=2, yoyo=True), show("#l-b", at=1.6),
    show("#l-c", "c", at=0.2, note="Calcium blockers: negative inotropy.")],
   hidden=["#fast", "#slow", "#g1", "#l-b", "#l-c"]),
 WN("{a}Nitroglycerin acts mainly on the veins and the large epicardial arteries, not the arterioles. {d}Calcium blockers are the treatment of choice for coronary vasospasm.",
    [W("a", "Nitroglycerin on arterioles", "**Veins** and large arteries."), W("d", "No calcium blockers in spasm", "They are the **treatment**.")]),
 R("Take home. {a}Slow the heart, soften the beat. {answer}B and C.",
   [("a", "**Beta** and **calcium** blockers lower demand")],
   "B, C"),
])
