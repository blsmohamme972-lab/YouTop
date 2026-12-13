from sb import *
from atlas import *
from parts import plaque

GR = "M470 330 C570 372 726 480 700 640 C694 676 684 700 672 716"
svg = SVG("-130 30 1090 900", ext() + f"""
  <clipPath id="tc"><path d="{VENT_X}"/></clipPath><g clip-path="url(#tc)"><path id="terr" d="M600 596 C680 610 760 560 800 520 L820 900 L540 900 C580 800 596 700 600 596 Z" fill="#6C7186"/></g>
  {plaque("pl", 664, 566, 13)}
  <text id="qm" x="640" y="800" style="font-size:130px;font-weight:700;fill:#25282D">?</text>
  <g id="gr">{tube(GR, 15, "art", cap="round")}</g>
  {lab("l-a", -112, 110, ["Angiography:", "the arteries,", "the old grafts"], cls="hl")}
  {lab("l-q", -112, 110, ["The muscle beyond:", "alive, or scar?"], cls="")}
  {lab("l-v", -112, 110, ["Viability test:", "the muscle is alive"], cls="good")}
  {lab("l-g", 800, 130, ["worth", "a graft"], (716, 520), "good", frm=(830, 180))}
  {lab("l-s", -112, 720, ["If it were scar:", "no benefit"], cls="s", lh=30)}
""")

save(145, "Reoperative coronary surgery", "29.5", [
 Q("The question. Which of the following diagnostic tests is not used to assess myocardial viability before reoperative coronary bypass?",
   "Which test is **not** used to assess **myocardial viability** before redo CABG?"),
 A("The correct answer is {reveal}D. {state}Coronary angiography.",
   ["Nuclear stress testing", "Magnetic resonance imaging", "Dobutamine echocardiography", "Coronary angiography", "Cardiac PET scanning"], 3,
   "**Angiography** shows the arteries, not whether the muscle is alive."),
 DIV,
 D("Pipes, or muscle",
   "{a}Coronary angiography draws the arteries and the old grafts. It shows where the block is. {q}It cannot show whether the muscle beyond the block is alive, or scar. {v}A viability test looks at the muscle itself. Living, hibernating muscle takes up tracer, or contracts when stimulated. {g}That muscle is worth a new graft. {s}Scar is not.",
   svg,
   [show("#pl", "a", pop=True, note="Angiography: the anatomy of the arteries and grafts."), pulse("#lad, #rca", at=0.4, times=2, scale=1.04), show("#l-a", at=0.2),
    show("#terr", "q", opacity=0.45, dur=0.8, note="Alive or scar? Angiography cannot tell."), show("#qm", at=0.6, pop=True), hide("#l-a", dur=0.2), show("#l-q", at=0.3),
    to("#terr", "v", fill="#F2A23A", dur=1.0, note="Viability imaging: living muscle takes up tracer, or shows contractile reserve."), hide("#qm", dur=0.3), hide("#l-q", dur=0.2), show("#l-v", at=0.3),
    drw("#gr path", "g", dur=1.4, note="Viable, hibernating muscle is worth revascularizing."), show("#l-g", at=0.6), hide("#terr", at=1.2, dur=1.0),
    show("#l-s", "s", note="Scar does not recover with a graft.")],
   hidden=["#terr", "#pl", "#qm", "#l-a", "#l-q", "#l-v", "#l-g", "#l-s"]),
 TB("What each test sees",
    "{a}Nuclear imaging: tracer taken up by living cells. {b}Dobutamine echocardiography: muscle that contracts when stimulated. {c}Magnetic resonance: late enhancement marks scar. {d}PET: glucose metabolism. {e}Angiography: anatomy only.",
    ["Test", "It shows"],
    [ROW(["Nuclear stress imaging", "Tracer uptake"], "a"), ROW(["Dobutamine echo", "Contractile reserve"], "b"), ROW(["Cardiac MRI", "Scar"], "c"), ROW(["PET", "Metabolism"], "d"),
     ROW(["Coronary angiography", "{-Anatomy only-}"], "e", True)]),
 R("Take home. {a}Viability is a question about muscle, not about arteries. {answer}Coronary angiography does not assess it.",
   [("a", "Viability: a question about **muscle**")],
   "D · **Coronary angiography**"),
])
