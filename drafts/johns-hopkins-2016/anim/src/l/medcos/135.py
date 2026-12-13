from sb import *
from atlas import *
from parts import lv_long, LVN

BIG = "M262 470 C300 720 400 800 450 810 C500 800 600 720 638 470 C700 500 560 840 450 840 C340 840 200 500 262 470 Z"
svg = SVG("100 40 1240 960", lv_long(LVN) + f"""
  <path id="inf" class="neutral" d="{BIG}"/>
  <g id="g1">{gauge("bp", 900, 240, 100, 420, "#C0392B", "pressure", 0.8)}</g>
  {lab("l-i", 760, 760, ["about 40% of the left", "ventricle lost: shock"], (450, 760), "bad")}
""")

save(135, "Cardiogenic shock after infarction", "135", [
 Q("The question. A sixty-seven-year-old with an acute infarction goes into cardiogenic shock within a day. Which statements are true?", "**Cardiogenic shock** after MI: which are true?"),
 A("The answers are {reveal}A and B. {state}Mortality rises more than tenfold, and age, ejection fraction, infarct size and a previous infarct predict it.",
   ["Mortality > 10× higher", "Predictors: age, EF, size, prior MI", "Losing 20% causes shock", "Revascularization contraindicated"], [0, 1], "**A** and **B**."),
 DIV,
 D("When too much muscle dies",
   "{i}Cardiogenic shock usually follows the loss of about forty percent of the left ventricle, all at once or added to an old infarct. {p}The pump fails, the pressure falls, and mortality rises more than tenfold.",
   svg,
   [show("#inf", "i", dur=1.0, note="About 40% of the LV lost."), show("#l-i", at=0.6),
    show("#g1", "p", dur=0.3), to("#bpf", at=0.3, attr=gset(240, 420, 0.25), dur=1.6, note="Cardiogenic shock.")],
   hidden=["#inf", "#g1", "#l-i"]),
 TB("Who goes into shock",
   "{a}Older age, a low ejection fraction, a large infarct, and a previous infarction predict cardiogenic shock. {r}And emergency revascularization is indicated, as the SHOCK trial showed.",
   ["Predictor", ""],
   [ROW(["Older age", "↑ risk"], "a"), ROW(["Low ejection fraction", "↑ risk"]), ROW(["Large infarct", "↑ risk"]), ROW(["Previous infarction", "↑ risk"]), ROW(["Revascularization", "Indicated (SHOCK)"], "r", hi=True)]),
 R("Take home. {a}Tenfold mortality, with predictable risks. {answer}A and B.",
   [("a", "Shock: **40%** lost, **10×** mortality")],
   "A, B"),
])
