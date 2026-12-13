from sb import *
from atlas import *

svg = SVG("-190 60 1120 880", f"""
  {vol("M330 150 C230 150 200 300 300 360 C400 420 600 420 700 360 C800 300 770 150 670 150 C600 110 400 110 330 150 Z", "lung", "alv", lx=.3, ly=.25)}
  <text x="500" y="250" text-anchor="middle" style="font-size:30px;font-weight:600;fill:#7C504A">alveoli, 100% oxygen</text>
  <path d="M60 480 L260 480" fill="none" stroke="#3F4D94" stroke-width="30" stroke-linecap="round"/>
  <path id="lung" d="M260 480 C320 480 330 400 400 380 L600 380 C670 400 680 480 740 480" fill="none" stroke="#3F4D94" stroke-width="30" stroke-linecap="round"/>
  <path id="byp" d="M260 480 C320 560 400 640 500 640 C600 640 680 560 740 480" fill="none" stroke="#3F4D94" stroke-width="30" stroke-linecap="round"/>
  <path id="out" d="M740 480 L900 480" fill="none" stroke="#8E5C80" stroke-width="30" stroke-linecap="round"/>
  <text x="500" y="700" text-anchor="middle" style="font-size:26px;font-weight:600;fill:#3F4D94">a hole in the heart: blood skips the lungs</text>
  <path id="f1" d="M60 480 L260 480 C320 480 330 400 400 380 L600 380 C670 400 680 480 740 480 L900 480" fill="none" stroke="none"/>
  <path id="f2" d="M60 480 L260 480 C320 560 400 640 500 640 C600 640 680 560 740 480 L900 480" fill="none" stroke="none"/>
  {lab("l-o", -170, 820, ["Blood through the lungs picks up plenty of oxygen"], cls="good", lh=30)}
  {lab("l-s", -170, 820, ["Shunted blood never meets the oxygen"], cls="bad", lh=30)}
  {lab("l-m", -170, 820, ["Mixed: PaO₂ only 125, where 670 is expected"], cls="hl", lh=30)}
""")

save(115, "Hypoxaemia and shunt", "115", [
 Q("The question. After mitral valve repair, a patient breathing 100% oxygen has a PaO2 of 125 mmHg. What does this point to?",
   "On **100% O₂**, **PaO₂ only 125**. This points to"),
 A("The correct answer is {reveal}A. {state}An anatomic right-to-left shunt.",
   ["Anatomic right-to-left shunting", "Diffusion abnormality", "Profound hypoventilation", "The normal response", "V/Q inequality"], 0,
   "A **right-to-left shunt**."),
 DIV,
 D("Blood that skips the lungs",
   "{o}On 100% oxygen, every ventilated alveolus fills with oxygen, and the blood passing it picks up plenty. {s}But in an anatomic right-to-left shunt, for example through a septal defect, venous blood bypasses the alveoli, and never meets the extra oxygen. {m}Mixed together, the arterial PaO2 stays low: 125, where a healthy person would reach about 670.",
   svg,
   [to("#lung", "o", stroke="#C0392B", dur=1.4, note="Ventilated alveoli: blood fully saturated on FiO₂ 1.0."), flow("#f1", at=0.4, until="m", count=6, dur=2.2, color="#F4C7BE", r=8), show("#l-o", at=0.3),
    flow("#f2", "s", until="m", count=5, dur=2.2, color="#C9D0EE", r=8, note="Anatomic shunt: blood bypasses the alveoli."), pulse("#byp", at=0.3, times=2, scale=1.0), hide("#l-o", dur=0.2), show("#l-s", at=0.3),
    show("#out", "m", dur=0.6, note="Shunt: PaO₂ barely rises with 100% oxygen (normal ≈ 670 mmHg)."), hide("#l-s", dur=0.2), show("#l-m", at=0.3)],
   hidden=["#out", "#l-o", "#l-s", "#l-m"]),
 CMP("The 100% oxygen test",
   "{a}With diffusion problems, V/Q inequality or hypoventilation, any alveolus that gets air becomes rich in oxygen, so the PaO2 rises greatly. {b}Only a true shunt keeps it low.",
   SIDE("a", "Diffusion, V/Q, hypoventilation", "good", ["PaO₂ **rises greatly**"]),
   SIDE("b", "Anatomic shunt", "bad", ["PaO₂ **stays low**", "blood skips the alveoli"])),
 R("Take home. {a}Oxygen cannot reach blood that never passes the lungs. {answer}A low PaO2 on 100% oxygen means a right-to-left shunt.",
   [("a", "No rise on 100% O₂: **shunt**")],
   "A · **Right-to-left shunt**"),
])
