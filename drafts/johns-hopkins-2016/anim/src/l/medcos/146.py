from sb import *
from atlas import *
from parts import lv_long, lv_morph, LVN, LVD

svg = SVG("100 40 1240 960", lv_long(LVN) + f"""
  {lab("l-s", 760, 220, ["silent ischaemia: a positive", "test, but no pain"], cls="hl")}
  {lab("l-f", 760, 520, ["years of it can scar and", "dilate the ventricle:", "ischaemic cardiomyopathy"], cls="bad")}
""")

save(146, "Silent ischaemia", "146", [
 Q("The question. A forty-two-year-old without symptoms has a positive exercise test for ischaemia. Which statements are true?", "**Silent ischaemia**: which are true?"),
 A("The answers are {reveal}B, C and D. {state}It can lead to heart failure, typical angina is relieved by rest, and breathlessness can be an angina equivalent.",
   ["Rare: under 5% are silent", "Can progress to heart failure", "Typical angina: relieved by rest", "Exertional dyspnoea: an angina equivalent"], [1, 2, 3], "**B, C, D**."),
 DIV,
 D("No pain, still damage",
   "{s}Silent ischaemia is common: the test is positive, but there is no pain. {f}Over years, repeated ischaemia can scar and dilate the ventricle, and the patient can reach heart failure from an ischaemic cardiomyopathy.",
   svg,
   [show("#l-s", "s", at=0.2, note="Silent ischaemia is common."), pulse("#lc", at=0.6, times=2, scale=1.02)] + lv_morph(to, LVD, 1.8, cue="f", note="Ischaemic cardiomyopathy.") + [show("#l-f", "f", at=0.8)],
   hidden=["#l-s", "#l-f"]),
 P("How angina shows",
   "{r}Typical angina is relieved promptly by rest or relaxation. {d}And breathlessness on exertion can be an angina equivalent, without chest pain. {a}Silent coronary disease is common, not rare.",
   [I("r", "Relieved by rest", "typical angina", "good"), I("d", "Exertional dyspnoea", "an angina equivalent", "good"), I("a", "Silent CAD rare?", "no: common", "bad")]),
 R("Take home. {a}No pain does not mean no disease. {answer}B, C and D.",
   [("a", "Silent ischaemia: **common**, can cause failure")],
   "B, C, D"),
])
