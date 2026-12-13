from sb import *
from atlas import *

def st(x0, y, n, dep):
    d = f"M{x0} {y}"
    for i in range(n): d += f" l40 0 q8 -12 16 0 l14 0 l6 10 l8 -80 l8 {80 + dep} l6 0 q30 0 50 {-dep} q20 -20 40 0 l30 0"
    return d
svg = SVG("-190 60 1120 880", f"""
  <rect x="-170" y="200" width="1060" height="200" rx="16" fill="#FBF9F4" stroke="#8F8A80" stroke-width="3"/>
  <text class="mono" x="-150" y="230">EXERCISE ECG</text>
  <path id="e0" d="{st(-150, 320, 4, 0)}" fill="none" stroke="#2F7D5B" stroke-width="5"/>
  <path id="e1" d="{st(-150, 320, 4, 26)}" fill="none" stroke="#E8B23A" stroke-width="5" opacity="0"/>
  <path id="e2" d="{st(-150, 320, 4, 60)}" fill="none" stroke="#C0392B" stroke-width="5" opacity="0"/>
  {gauge("sv", 760, 460, 100, 300, "#2F7D5B", "survival", 0.9)}
  {person(300, 760, "walker", "ven", 240)}
  {lab("l-n", -170, 500, ["A negative test:", "a good outlook"], cls="good")}
  {lab("l-m", -170, 500, ["Ischaemia earlier,", "and deeper"], cls="hl")}
  {lab("l-s", -170, 500, ["Strongly positive:", "lower survival"], cls="bad")}
""")

save(126, "Prognosis of coronary artery disease", "126", [
 Q("The question. Which statement about the prognosis of coronary artery disease is correct?",
   "**Prognosis** of coronary disease: which is correct?"),
 A("The correct answer is {reveal}E. {state}The degree of positivity on exercise testing is associated with lower survival.",
   ["2-vessel: 5-year survival over 95%", "3-vessel: 10-year survival over 75%", "Left main: 5-year survival 80%", "Single LAD better than single RCA", "Strongly positive exercise test: lower survival"], 4,
   "A **strongly positive** exercise test: **lower survival**."),
 DIV,
 D("The harder the test, the worse the outlook",
   "{n}With a negative exercise test, the outlook is good. {m}The earlier and the deeper the ischaemia on exercise, {s}the worse the prognosis. The degree of positivity is associated with lower survival.",
   svg,
   [show("#l-n", "n", note="Graded exercise testing."), to("#walker", at=0.2, x=60, dur=2.0),
    hide("#e0", "m", dur=0.4, note="Earlier, deeper ST depression."), to("#e1", at=0.3, opacity=1, dur=0.6), to("#svf", at=0.4, attr=gset(460, 300, 0.6), dur=1.6), hide("#l-n", dur=0.2), show("#l-m", at=0.3),
    hide("#e1", "s", dur=0.4, note="Strongly positive test: lower survival."), to("#e2", at=0.3, opacity=1, dur=0.6), to("#svf", at=0.4, attr=gset(460, 300, 0.3), dur=1.6), hide("#l-m", dur=0.2), show("#l-s", at=0.3)],
   hidden=["#l-n", "#l-m", "#l-s"]),
 TB("The other statements",
   "{a}Untreated left main stenosis reduces five-year survival to about 40 to 60%, not 80. {b}Single-vessel disease of the LAD is worse than of the right coronary, because it supplies far more muscle.",
   ["", "In fact"],
   [ROW(["Left main, 5-year survival", "≈ **40-60%**"], "a"), ROW(["Single LAD vs single RCA", "LAD **worse**"], "b")]),
 R("Take home. {a}Ischaemia that comes early and deep on exercise means more muscle at risk. {answer}Degree of positivity predicts lower survival.",
   [("a", "Strongly positive ETT: **worse prognosis**")],
   "E · **Positivity: lower survival**"),
])
