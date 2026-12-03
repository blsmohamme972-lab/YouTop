from sb import *
from parts import *

field, C = myocardium(rows=5)
x1, y1 = C(1, 1); x2, y2 = C(3, 3); x3, y3 = C(2, 0); xc, yc = C(2, 2)
cap = lambda i, x, y: f'<g id="cap{i}"><ellipse cx="{x:.0f}" cy="{y:.0f}" rx="40" ry="24" fill="#F8E6E0" stroke="#D9584A" stroke-width="7"/></g>'
svg = SVG("0 0 900 880", f"""
  <text class="mono" x="450" y="70" text-anchor="middle">ENDOMYOCARDIAL BIOPSY</text>
  {field}
  {cells(x1 + 78, y1 + 44, 8, "f1", 86, 36, seed=3)}
  {cells(x2 + 78, y2 - 44, 9, "f2", 96, 40, seed=5)}{cells(x3 + 78, y3 + 44, 8, "f2", 90, 38, seed=8)}
  {cells(450, 340, 26, "f3", 380, 190, seed=11)}{cells(450, 340, 16, "f3", 230, 100, seed=12)}
  <g id="amr">{cap(1, xc - 78, yc - 44)}{cap(2, xc + 78, yc + 44)}
    <ellipse class="c4d ln-sysA" stroke-width="9" cx="{xc - 78:.0f}" cy="{yc - 44:.0f}" rx="50" ry="33"/><ellipse class="c4d ln-sysA" stroke-width="9" cx="{xc + 78:.0f}" cy="{yc + 44:.0f}" rx="50" ry="33"/>
    <circle class="neutral" cx="{xc - 90:.0f}" cy="{yc - 44:.0f}" r="13"/><circle class="neutral" cx="{xc - 62:.0f}" cy="{yc - 44:.0f}" r="13"/><circle class="neutral" cx="{xc + 68:.0f}" cy="{yc + 44:.0f}" r="13"/><circle class="neutral" cx="{xc + 96:.0f}" cy="{yc + 44:.0f}" r="13"/>
  </g>
  <g id="g1"><text class="big" x="450" y="640" text-anchor="middle">1R · mild</text><text class="s" x="450" y="684" text-anchor="middle">infiltrate with at most one focus of damage</text></g>
  <g id="g2"><text class="bad big" x="450" y="640" text-anchor="middle">2R · moderate</text><text class="s" x="450" y="684" text-anchor="middle">two or more foci of myocyte injury</text></g>
  <g id="g3"><text class="bad big" x="450" y="640" text-anchor="middle">3R · severe</text><text class="s" x="450" y="684" text-anchor="middle">diffuse infiltrate, many foci, oedema or haemorrhage</text></g>
  <g id="g4"><text class="hl big" x="450" y="640" text-anchor="middle">Antibody-mediated</text><text class="s" x="450" y="684" text-anchor="middle">C4d on the capillaries, macrophages inside them</text></g>
""")
dmg2 = "#m11 rect, #m33 rect, #m20 rect"; dmg3 = "#m02 rect, #m13 rect, #m22 rect, #m31 rect, #m42 rect, #m24 rect"

save(245, "Heart transplant rejection", "49.5", [
 Q("The question. Which finding is characteristic of moderate or severe cardiac rejection?",
   "Which of the following is characteristic of **moderate or severe** cardiac rejection?"),
 A("The correct answer is {reveal}A: multiple foci of myocyte injury. {state}Moderate and severe cellular rejection are defined by damage to the muscle cells in more than one place.",
   ["Multiple foci of myocyte injury", "Positive staining for complement C4d", "Heavy infiltrate of lymphocytes interdigitating between myocytes",
    "Macrophages filling arterioles and capillaries", "Plugging of small blood vessels with thrombin"], 0,
   "Grades **2R and 3R** show **multiple foci of myocyte injury**."),
 DIV,
 D("Count the foci",
   "{g1}Mild rejection, 1 R: lymphocytes, with no more than one focus of myocyte damage. {g2}Moderate, 2 R: two or more foci, each with injured myocytes. {g3}Severe, 3 R: the infiltrate is diffuse, with many foci, oedema or haemorrhage. {amr}C 4 d on the capillaries, and macrophages inside them, are a different disease: antibody-mediated rejection.",
   svg,
   [show(".f1", "g1", stagger=0.06, note="One focus at most: mild."), show("#g1"), to("#m11 rect", at=0.8, fill="#E8472A", stroke="#8E2B1A", dur=0.5),
    hide("#g1", "g2", dur=0.2), show("#g2", dur=0.3), show(".f2", stagger=0.04), to(dmg2, at=0.6, fill="#E8472A", stroke="#8E2B1A", dur=0.6, note="Several foci of injured myocytes: moderate."),
    hide("#g2", "g3", dur=0.2), show("#g3", dur=0.3), show(".f3", stagger=0.02), to(dmg3, at=0.6, fill="#E8472A", stroke="#8E2B1A", dur=0.6, stagger=0.08, note="Diffuse damage: severe."),
    hide("#g3", "amr", dur=0.2), to(".f1, .f2, .f3", opacity=0.12, dur=0.5), to(".myo rect", fill="#E7A193", stroke="#A9574A", dur=0.5),
    show("#amr", at=0.4, note="Antibody-mediated rejection is read on the vessels, not on the myocytes."), pulse(".c4d", at=0.9, times=2, scale=1.12), show("#g4", at=0.5)],
   hidden=["#amr"]),
 WN("{a}C 4 d staining {b}and macrophages in the capillaries are the marks of antibody-mediated rejection, not of cellular rejection.",
    [W("a", 1, "C4d: antibody-mediated rejection"), W("b", 3, "Intravascular macrophages: antibody-mediated rejection")]),
 R("Take home. {a}Cellular rejection is graded by myocyte damage: one focus is mild, several are moderate. {answer}Moderate or severe: multiple foci of myocyte injury.",
   [("a", "One focus: **1R**. Two or more: **2R**. Diffuse: **3R**")],
   "A · **Multiple foci of myocyte injury**"),
])
