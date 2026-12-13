from sb import *
from atlas import *

DN = "M520 760 C600 690 700 670 790 700 C830 714 850 740 860 770 L860 900 L520 900 Z"
DU = "M520 760 C590 560 690 500 780 530 C830 550 850 660 860 770 L860 900 L520 900 Z"
svg = SVG("-190 40 1120 940", f"""
  <path d="M120 120 C60 300 50 560 70 900 L880 900 C900 560 890 300 830 120 C700 80 250 80 120 120 Z" fill="#2A2E35"/>
  {vol("M150 200 C120 360 110 560 150 740 C260 700 360 720 430 760 L430 220 C350 170 230 160 150 200 Z", "tis", "rl", lx=.3, ly=.2)}
  {vol("M520 220 C600 170 720 160 800 200 C830 360 840 560 800 740 C700 700 600 700 520 760 Z", "tis", "ll", lx=.3, ly=.2)}
  <path d="M80 770 C160 690 260 680 340 700 C380 710 410 735 430 760 L430 900 L80 900 Z" fill="#6B6F76" stroke="#E8DDC6" stroke-width="8"/>
  <path id="dia" d="{DN}" fill="#6B6F76" stroke="#E8DDC6" stroke-width="8"/><text class="mono" x="650" y="860" style="fill:#E8DDC6">LEFT DOME</text>
  <path d="M430 220 C460 200 500 200 520 220 L520 900 L430 900 Z" fill="#C4867A"/>
  <path id="phr" d="M560 150 C560 300 560 420 580 520 C600 600 630 650 660 690" fill="none" stroke="#E0B83A" stroke-width="7"/>
  <g id="duct"><circle cx="560" cy="260" r="26" fill="none" stroke="#E8472A" stroke-width="6"/><path d="M536 254 L584 268" stroke="#4E545B" stroke-width="8" stroke-linecap="round"/></g>
  <g id="hurt"><path d="M540 300 L580 330 M580 300 L540 330" stroke="#E8472A" stroke-width="8" stroke-linecap="round"/></g>
  {lab("l-d", -170, 130, ["The duct is tied,", "beside the phrenic", "nerve"], (560, 260), "", frm=(60, 200))}
  {lab("l-p", -170, 130, ["The nerve is", "injured: the left", "diaphragm rises"], cls="bad")}
  {lab("l-f", -170, 950, ["fluoroscopy confirms it if in doubt"], cls="s", lh=30)}
""")

save(81, "Phrenic nerve injury after PDA ligation", "81", [
 Q("The question. A three-year-old boy has a patent ductus ligated. He is extubated, but his chest X-ray shows a raised left hemidiaphragm. What is the best treatment?",
   "After **PDA ligation**, an **extubated** child with a **raised left hemidiaphragm**. Best treatment?"),
 A("The correct answer is {reveal}D. {state}Observation.",
   ["Diaphragmatic plication", "Intubation", "Phrenic nerve stimulator", "Observation", "Phrenic nerve grafting"], 3,
   "He breathes on his own: **observe**."),
 DIV,
 D("A nerve beside the duct",
   "{d}The left phrenic nerve runs down close to the ductus. Ligating the duct can injure it, though rarely. {p}The paralysed left diaphragm then rises, and the X-ray shows it. {f}Fluoroscopy can confirm it if there is doubt.",
   svg,
   [show("#duct", "d", pop=True, note="PDA ligation near the left phrenic nerve."), pulse("#phr", at=0.4, times=2), show("#l-d", at=0.3),
    show("#hurt", "p", pop=True, note="Phrenic nerve injury: a rare complication."), to("#dia", at=0.4, attr={"d": DU}, dur=1.6, note="Elevated left hemidiaphragm on the chest X-ray."), hide("#l-d", dur=0.2), show("#l-p", at=0.3),
    show("#l-f", "f", note="Fluoroscopy (sniff test) confirms paradoxical movement.")],
   hidden=["#duct", "#hurt", "#l-d", "#l-p", "#l-f"]),
 CMP("It depends on the breathing",
   "{a}If the child is already extubated and breathing, support is all that is needed: watch and wait. {b}If the child is still on the ventilator and cannot be weaned, the diaphragm may need plication.",
   SIDE("a", "Extubated", "good", ["**observation**", "supportive care"]),
   SIDE("b", "Still intubated", "bad", ["cannot wean", "**plication** may help"])),
 R("Take home. {a}A raised hemidiaphragm in a child who breathes on his own. {answer}Observation is the best treatment.",
   [("a", "Phrenic palsy, extubated: **observe**")],
   "D · **Observation**"),
])
