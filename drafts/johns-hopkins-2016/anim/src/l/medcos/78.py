from sb import *
from atlas import *
from valves import mech, tissue

BAR = lambda i, y, w, c, t: f'<g id="{i}"><rect x="460" y="{y}" width="{w}" height="56" rx="28" fill="{c}"/><text x="480" y="{y + 38}" style="fill:#FBF9F4;font-size:28px;font-weight:700">{t}</text></g>'
svg = SVG("60 120 1200 760", mech("mv1", 280, 330) + tissue("tv1", 280, 650) + BAR("bm", 300, 700, "#2F7D5B", "decades: rarely fails") + BAR("bt", 620, 360, "#C3952E", "10 to 15 years") + f"""
  {lab("l-w", 470, 820, ["fatal warfarin bleeding: well under 1% a year"], cls="good")}
""")

save(78, "Four false statements", "78", [
 Q("The question. Which statements about prosthetic valves are not true?", "Prosthetic valves: which are **not** true?"),
 A("The answers are {reveal}A, B, C and D. {state}All four statements are false.",
   ["Bioprostheses: high haemolysis", "Bioprostheses: less endocarditis", "Mechanical valves fail at 7 to 10 years", "Warfarin deaths near 5% a year"], [0, 1, 2, 3], "**All four** are false."),
 DIV,
 D("How long each lasts",
   "{m}Modern mechanical valves rarely fail structurally, even after decades. {t}It is tissue valves that wear out, after about ten to fifteen years. {w}And fatal bleeding on warfarin occurs in well under one percent of patients a year, nowhere near five.",
   svg,
   [show("#mv1", "m", pop=True), show("#bm", at=0.4, dur=1.0, note="Mechanical valves rarely fail structurally."),
    show("#tv1", "t", pop=True), show("#bt", at=0.4, dur=0.8, note="Tissue valves wear out after 10-15 years."),
    show("#l-w", "w", at=0.2, note="Warfarin mortality is well below 1% a year.")],
   hidden=["#mv1", "#tv1", "#bm", "#bt", "#l-w"]),
 TB("Claim and truth",
   "{a}Haemolysis is not a typical problem of tissue valves. {b}Endocarditis is about as common with both kinds. {c}Mechanical valves do not fail at seven to ten years. {d}Warfarin deaths are far below five percent.",
   ["Claim", "Truth"],
   [ROW(["Tissue: high haemolysis", "Not typical"], "a"), ROW(["Tissue: less endocarditis", "Similar risk"], "b"), ROW(["Mechanical fails at 7-10 y", "Rarely fails"], "c"), ROW(["Warfarin deaths ~5%/y", "Well under 1%"], "d")]),
 R("Take home. {a}Mechanical lasts, tissue wears, warfarin rarely kills. {answer}All four are false.",
   [("a", "**All four** statements are false")],
   "A, B, C, D"),
])
