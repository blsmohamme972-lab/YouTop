from sb import *
from parts import *

field, C = myocardium()
x1, y1 = C(1, 1); x2, y2 = C(3, 3); x3, y3 = C(2, 0)
svg = SVG("0 0 900 880", f"""
  <text class="mono" x="450" y="70" text-anchor="middle">ENDOMYOCARDIAL BIOPSY</text>
  {field}
  {cells(x1 + 78, y1 + 44, 6, "f1", 70, 30, seed=3)}
  {cells(x2 + 78, y2 - 44, 9, "f2", 96, 40, seed=5)}{cells(x3 + 78, y3 + 44, 8, "f2", 90, 38, seed=8)}
  <g id="g1"><text class="big" x="450" y="640" text-anchor="middle">1R · mild</text><text class="s" x="450" y="684" text-anchor="middle">a light infiltrate, at most one focus of damage</text></g>
  <g id="ok"><rect class="sysB" x="150" y="730" width="600" height="104" rx="52"/><text class="big" x="450" y="796" text-anchor="middle" style="fill:#FBF9F4">No treatment: watch</text></g>
  <g id="g2"><text class="bad big" x="450" y="640" text-anchor="middle">2R · moderate</text><text class="s" x="450" y="684" text-anchor="middle">two or more foci with myocyte damage</text></g>
  <g id="rx"><rect class="sysA" x="150" y="730" width="600" height="104" rx="52"/><text class="big" x="450" y="796" text-anchor="middle">IV steroid pulse</text></g>
""")

save(244, "Heart transplant rejection", "49.4", [
 Q("The question. A heart transplant biopsy is graded mild, 1 R, with no antibody-mediated rejection. What is the most appropriate therapy?",
   "Heart transplant biopsy: **mild (1R)**, with **no antibody-mediated rejection (AMR0)**.", ask="What is the most appropriate therapy?"),
 A("The correct answer is {reveal}A: no treatment. {state}Mild cellular rejection, grade 1 R, usually settles by itself.",
   ["No treatment", "Two-week course of ATGAM", "Intravenous corticosteroid pulse", "IVIg with or without rituximab", "Basiliximab (anti-CD25 antibody) treatment"], 0,
   "Grade **1R** without antibody-mediated rejection needs **no treatment**, only surveillance."),
 DIV,
 D("How much is too much",
   "{n}The biopsy is graded by the lymphocytes among the heart muscle cells. {g1}Grade 1 R: a light infiltrate, with at most one focus of myocyte damage. {ok}It settles by itself, so it is only watched, with surveillance biopsies. {g2}Two or more foci of damage make grade 2 R. {rx}That is treated with a steroid pulse.",
   svg,
   [pulse(".myo", "n", times=1, scale=1.03, stagger=0.02, note="Normal myocardium: no infiltrate, grade 0."),
    show(".f1", "g1", stagger=0.08, note="1R: lymphocytes between the cells, hardly any damage."), show("#g1"),
    show("#ok", "ok", pop=True, note="More immunosuppression would only add harm."),
    hide("#g1", "g2", dur=0.2), hide("#ok", dur=0.3), show("#g2", dur=0.3), show(".f2", stagger=0.04),
    to("#m11 rect, #m33 rect, #m20 rect", at=0.7, fill="#E8472A", stroke="#8E2B1A", dur=0.6, note="2R: several foci, each with injured myocytes."),
    show("#rx", "rx", pop=True)]),
 TB("Grade and therapy",
    "{a}Grade 2 R or higher, or any rejection with haemodynamic compromise: pulse steroids. {b}Antithymocyte globulin is added when it is severe or resistant. {c}Antibody-mediated rejection: I V I G, with or without rituximab.",
    ["Biopsy", "Therapy"],
    [ROW(["0R or 1R, stable", "{+None: surveillance biopsies+}"], None, True), ROW(["2R or 3R, or unstable", "IV corticosteroid pulse"], "a"),
     ROW(["Severe or steroid-resistant", "Antithymocyte globulin"], "b"), ROW(["Antibody-mediated", "IVIg, with or without rituximab"], "c")]),
 R("Take home. {a}Treat the grade and the patient, not the mere presence of lymphocytes. {answer}Grade 1 R, no antibody-mediated rejection: no treatment.",
   [("a", "Treat from **2R**, or when the heart **fails**")],
   "A · **No treatment**"),
])
