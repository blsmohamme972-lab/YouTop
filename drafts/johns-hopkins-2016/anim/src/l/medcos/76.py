from sb import *
from atlas import *
from valves import mech, tissue

svg = SVG("60 120 1200 760", mech("mv1", 280, 330) + tissue("tv1", 280, 650) + f"""
  <g id="wm"><rect x="460" y="300" width="700" height="56" rx="28" fill="#C0392B"/><text x="480" y="338" style="fill:#FBF9F4;font-size:28px;font-weight:700">warfarin for life</text></g>
  <g id="wt"><rect x="460" y="620" width="160" height="56" rx="28" fill="#2F7D5B"/><text x="480" y="658" style="fill:#FBF9F4;font-size:28px;font-weight:700">~3 mo</text></g>
  <text id="tt" class="s" x="640" y="660">then none, in sinus rhythm</text>
""")

save(76, "Warfarin and valve type", "76", [
 Q("The question. Which statement is not true?", "Which is **not** true?"),
 A("The answer is {reveal}B. {state}A bioprosthetic mitral valve does not need lifelong warfarin.",
   ["Annular TR alone: no replacement", "Every mitral prosthesis needs warfarin", "Tricuspid replacement: tissue valve", "Renal failure: relative indication for tissue"], 1,
   "**B** is not true."),
 DIV,
 D("Two kinds of valve",
   "{m}A mechanical mitral valve needs warfarin for life. {t}A tissue valve, in a patient in sinus rhythm, needs it only for the first few months, while the sewing ring heals over. So it is not true that every mitral prosthesis needs warfarin.",
   svg,
   [show("#mv1", "m", pop=True), drw("#wm rect", at=0.4, dur=1.2), show("#wm", at=0.3, dur=0.3, note="Mechanical: lifelong warfarin."),
    show("#tv1", "t", pop=True), show("#wt", at=0.4, dur=0.6, note="Tissue, sinus rhythm: a few months only."), show("#tt", at=0.9)],
   hidden=["#mv1", "#tv1", "#wm", "#wt", "#tt"]),
 P("The true ones",
   "{a}Tricuspid regurgitation from a dilated annulus alone is repaired with an annuloplasty, not a new valve. {c}When the tricuspid valve must be replaced, a tissue valve is preferred. {d}The book also counts chronic renal failure as a reason for a tissue valve, though this is debated.",
   [I("a", "Annular TR: annuloplasty", "true", "good"), I("c", "Tricuspid: tissue valve", "true", "good"), I("d", "Renal failure: tissue", "the book: true; debated", "")]),
 R("Take home. {a}Mechanical for life; tissue only for months. {answer}B is not true.",
   [("a", "Tissue in sinus rhythm: **no lifelong warfarin**")],
   "B · **not true**"),
])
