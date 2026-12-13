from sb import *
from atlas import *
from parts import plaque

svg = SVG("-60 30 1420 900", ext() + plaque("p1", 652, 560, 15) + f"""
  <path id="cath" d="M1100 120 C900 160 760 200 700 260 C660 300 650 400 652 540" fill="none" stroke="#565A61" stroke-width="7" stroke-linecap="round"/>
  {lab("l-r", 910, 300, ["pain again a day after", "thrombolysis: the artery", "is threatened"], (652, 560), "bad")}
  {lab("l-c", 910, 520, ["catheterize: the", "anatomy decides"], (700, 300), "")}
""")

save(144, "Pain again after thrombolysis", "144", [
 Q("The question. A day after successful thrombolysis, chest pain returns. Which statements are true?", "**Recurrent pain** after thrombolysis: which are true?"),
 A("The answers are {reveal}C and D. {state}Catheterize: one vessel gets PTCA, several get bypass.",
   ["Repeat thrombolysis alone", "Early elective PTCA would have prevented it", "Single vessel: PTCA", "Multivessel: bypass", "Wait 30 days before bypass"], [2, 3], "**C** and **D**."),
 DIV,
 D("Look at the arteries",
   "{r}Pain returning a day after thrombolysis means the artery is threatened again. {c}Catheterization is indicated, and what it shows decides the treatment.",
   svg,
   [show("#p1", "r", pop=True), pulse("#p1", at=0.4, times=3, scale=1.2, note="Recurrent ischaemia."), show("#l-r", at=0.6),
    drw("#cath", "c", dur=1.4, note="Catheterization."), show("#l-c", at=1.0)],
   hidden=["#p1", "#cath", "#l-r", "#l-c"]),
 CMP("One vessel or many",
   "{s}Single-vessel disease: balloon angioplasty. {m}Multivessel disease: operative bypass, without waiting thirty days.",
   SIDE("s", "One vessel", "good", ["PTCA"]),
   SIDE("m", "Several vessels", "good", ["Bypass grafting", "No 30-day delay"])),
 WN("{a}Repeating thrombolysis alone is not enough. {b}Early routine angioplasty after thrombolysis did not prevent this in the trials of the time.",
    [W("a", "Repeat lysis alone", "**Not** enough."), W("b", "Early routine PTCA", "Did **not** prevent it.")]),
 R("Take home. {a}Catheterize; one vessel, a balloon; many, a bypass. {answer}C and D.",
   [("a", "Anatomy decides: **PTCA** or **CABG**")],
   "C, D"),
])
