from sb import *
from atlas import *
from parts import axes, badge

CUR = "M200 240 C320 260 420 400 560 520 C700 620 860 680 1000 700"
svg = SVG("60 100 1180 800", axes(180, 760, 1060, 200, "hours from the start of pain", "muscle saved") + f"""
  <path id="cur" d="{CUR}" fill="none" stroke="#2F7D5B" stroke-width="8" stroke-linecap="round"/>
  {badge("b-e", 240, 180, "the first hour: the most", "#2F7D5B")}
  <g id="iv"><rect x="820" y="220" width="170" height="70" rx="35" fill="#2D6CB0"/><text x="905" y="266" text-anchor="middle" style="fill:#FBF9F4;font-size:28px;font-weight:700">into a vein</text></g>
""")

save(136, "Thrombolysis for a heart attack", "136", [
 Q("The question. A fifty-two-year-old has an acute infarction on the ECG. Which statement is true?", "**Acute MI**: which is true about thrombolysis?"),
 A("The answer is {reveal}A. {state}Thrombolysis should be considered at once: the earlier, the greater the benefit.",
   ["Give it at once: earlier is better", "tPA better than SK or APSAC", "Needs intracoronary catheter", "Heparin and aspirin add nothing"], 0, "**Give it early**."),
 DIV,
 D("Time is muscle",
   "{c}The benefit of thrombolysis falls with every hour after the pain begins: the earlier the clot dissolves, the more muscle is saved. {v}The drug is given into a vein; no catheter is needed.",
   svg,
   [drw("#cur", "c", dur=2.0, note="Benefit falls with delay."), show("#b-e", at=0.6, pop=True),
    show("#iv", "v", pop=True, note="Intravenous: no catheter needed.")],
   hidden=["#cur", "#b-e", "#iv"]),
 WN("{c}No catheter is needed. {d}Aspirin adds a large benefit, as ISIS-2 showed, and heparin is given with some agents. {b}The book counts tPA as no better than streptokinase; the later GUSTO-I trial found accelerated tPA slightly better.",
    [W("c", "Intracoronary catheter", "**Intravenous**."), W("d", "No added benefit", "**Aspirin** helps a lot."), W("b", "tPA better", "Book: no; GUSTO: slightly.")]),
 R("Take home. {a}Do not wait: dissolve the clot early. {answer}A.",
   [("a", "Thrombolysis: **the earlier, the better**")],
   "A · **At once**"),
])
