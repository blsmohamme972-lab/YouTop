from sb import *
from atlas import *
from parts import sector

FAB = "M300 640 C296 440 330 360 420 300 C520 232 660 250 710 340"
STN = "M712 344 C748 420 742 560 740 760"
CR = "".join(f'<path d="M{x - 26} {y} L{x + 26} {y}" stroke="#A8A295" stroke-width="3" transform="rotate({a} {x} {y})"/>' for x, y, a in ((304, 600, 0), (306, 540, 4), (314, 480, 10), (330, 420, 22), (360, 370, 38), (400, 320, 52), (450, 286, 70), (510, 262, 82), (570, 256, 92), (630, 268, 108), (680, 300, 130)))
MESH = "".join(f'<path d="M{716 + (k % 2) * 0} {y} l28 34 l-28 34" fill="none" stroke="#4E545B" stroke-width="4"/>' for k, y in enumerate(range(380, 740, 68)))
svg = SVG("-60 40 1300 900", coarct() + f"""
  <g id="fab">{tube(FAB, 78, "neu", cap="round")}{CR}</g>
  <g id="stn">{tube(STN, 62, "neu", cap="round")}{MESH}</g>
  <g id="pie"><circle cx="1020" cy="560" r="130" fill="#EDE6D6" stroke="#A8935F" stroke-width="4"/><path d="{sector(1020, 560, 0, 130, -90, 90)}" fill="#C0392B" opacity=".85"/>
    <text x="1020" y="740" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#C0392B">≈ half of deaths:</text><text x="1020" y="776" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#C0392B">multiple organ failure</text></g>
  {lab("l-f", 860, 150, ["one stage: a graft for", "the arch, with a stented", "trunk 'frozen' into the", "descending aorta"], (740, 560), "hl", frm=(854, 144))}
""")

save(196, "Frozen elephant trunk", "196", [
 Q("The question. The frozen elephant trunk repairs the aortic arch and proximal descending aorta in one stage. Which statement about it is correct?",
   "**Frozen elephant trunk**: which is correct?"),
 A("The correct answer is {reveal}B. {state}Multiple organ failure is the most frequent cause of death.",
   ["Mortality over 20%", "Multiple organ failure: commonest cause of death", "Spinal cord injury in 25%", "Cerebral perfusion time strongly predicts death", "Five-year survival 85-90%"], 1,
   "**Multiple organ failure** is the commonest cause of death."),
 DIV,
 D("Arch and trunk in one go",
   "{f}A graft replaces the arch, and a stented graft is passed from the open arch into the descending aorta, where it is left 'frozen'. {m}In a meta-analysis of seventeen studies, multiple organ failure was the most frequent cause of death: about half of all deaths.",
   svg,
   [hide("#co", dur=0.01), show("#fab", "f", dur=1.0, note="One-stage arch replacement with a stented descending trunk."), show("#stn", at=1.0, dur=1.0), show("#l-f", at=0.4),
    show("#pie", "m", dur=0.8, note="Multiple organ failure: about half of deaths (meta-analysis of 17 studies).")],
   hidden=["#fab", "#stn", "#pie", "#l-f"]),
 TB("The numbers", "{a}Early mortality averaged about eight percent. {b}Spinal cord injury and stroke each affected about five percent. {c}Bypass, ischaemic and arrest times correlated strongly with death; cerebral perfusion time only moderately. {d}Five-year survival ranged from about sixty-three to eighty-eight percent.",
    ["Outcome", "Meta-analysis"],
    [ROW(["Early mortality", "≈ **8%** (0-18%)"], "a"), ROW(["Spinal cord injury · stroke", "≈ **5%** each"], "b"),
     ROW(["Cerebral perfusion time", "only **moderate** link"], "c"), ROW(["5-year survival", "≈ **63-88%**"], "d")]),
 R("Take home. {a}About eight percent die early. {answer}Multiple organ failure is the commonest cause.",
   [("a", "Mortality **≈8%** · SCI **≈5%**")],
   "B · **Multiple organ failure**"),
])
