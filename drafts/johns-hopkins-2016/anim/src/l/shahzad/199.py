from sb import *
from atlas import *
from parts import lv_long, lv_morph, LVN, badge

LVH = dict(LVN); LVH.update(wall="M214 300 C208 590 336 830 450 872 C564 830 692 590 686 300 Z", cav="M330 300 C330 500 396 676 450 704 C504 676 570 500 570 300 Z")
svg = SVG("100 40 1200 940", DEFS + lv_long(LVH) + f"""
  {badge("b-f", 820, 300, "Freestyle: stentless pig root", "#2D6CB0")}
  {badge("b-h", 820, 380, "homograft: a donor's human valve", "#7A4FA0")}
  {badge("b-m", 820, 620, "LV mass falls: comparable", "#2F7D5B")}
  {lab("l-h", 820, 140, ["aortic valve disease:", "the left ventricle grows", "thick and heavy"], cls="bad")}
  {lab("l-r", 820, 140, ["after replacement the", "muscle thins again"], cls="good")}
""")

save(199, "Freestyle or homograft", "199", [
 Q("The question. Compared with homografts, what is the Medtronic Freestyle stentless bioprosthesis associated with?",
   "**Freestyle** stentless valve vs **homograft**: which is true?"),
 A("The correct answer is {reveal}D. {state}A comparable reduction in left ventricular mass index.",
   ["Higher hospital mortality", "Inferior 8-year survival", "Superior 8-year survival", "Comparable fall in LV mass index", "Superior fall in LV mass index"], 3,
   "A **comparable fall** in LV mass."),
 DIV,
 D("Two stentless valves, one result",
   "{h}In aortic valve disease the left ventricle grows thick and heavy. {v}Two stentless replacements were compared: the Freestyle, a pig's aortic root, and the homograft, a donor's human valve. {r}After either, the muscle thins again, and in three randomised studies the fall in mass was comparable.",
   svg,
   [show("#l-h", "h", note="LV hypertrophy in aortic valve disease."), pulse("#lw", at=0.4, times=2, scale=1.02),
    show("#b-f", "v", pop=True, note="Freestyle: stentless porcine root; homograft: human donor valve."), show("#b-h", at=0.6, pop=True)]
   + lv_morph(to, LVN, 2.0, cue="r", note="Comparable LVMI regression (meta-analysis of 3 RCTs).") + [hide("#l-h", "r", dur=0.2), show("#l-r", "r", at=0.3), show("#b-m", "r", at=2.0, pop=True)],
   hidden=["#b-f", "#b-h", "#b-m", "#l-h", "#l-r"]),
 TB("Side by side", "{a}Hospital mortality was comparable, {b}and so was survival at eight years. {c}The fall in left ventricular mass was comparable, not superior.",
    ["Outcome", "Freestyle vs homograft"],
    [ROW(["Hospital mortality", "≈4.5% vs 5.3%: **comparable**"], "a"), ROW(["8-year survival", "≈80% vs 77%: **comparable**"], "b"), ROW(["LV mass index fall", "**comparable**"], "c", hi=True)]),
 R("Take home. {a}Freestyle and homograft were alike in death and survival. {answer}And alike in the fall of left ventricular mass.",
   [("a", "Mortality and 8-year survival: **alike**")],
   "D · **Comparable** LV mass regression"),
])
