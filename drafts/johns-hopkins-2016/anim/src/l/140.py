from sb import *
from atlas import *
from parts import clamp, plaque, LIMA, badge

BR = "M250 400 C240 280 340 190 500 190 C660 190 780 270 780 390 C780 460 740 510 680 520 C660 570 600 590 560 570 L548 640 L470 640 L478 552 C400 560 290 520 250 400 Z"
gy = "".join(f'<path d="{d}" fill="none" stroke="#A8935F" stroke-width="7" stroke-linecap="round" opacity=".7"/>' for d in ("M320 330 C360 290 400 330 440 290 C470 260 520 300 560 260", "M300 420 C350 390 380 440 430 400 C480 360 520 420 580 370 C620 340 680 380 720 340", "M380 500 C420 470 470 520 520 480 C570 440 620 500 680 450"))
emb = "".join(f'<circle class="em" cx="{x}" cy="{y}" r="16" fill="#25282D"/>' for x, y in ((360, 360), (470, 300), (590, 330), (520, 430), (660, 420)))
svg = SVG("-130 -210 1090 1140", f"""
  <g transform="translate(335 -290) scale(.5)">{vol(BR, "tis", "br", lx=.35, ly=.25)}{gy}<g id="emb">{emb}</g></g>
  {ext()}{plaque("q1", 446, 310, 13)}{plaque("q2", 474, 214, 13)}{plaque("q3", 566, 152, 13)}{clamp()}
  <path id="fe" d="M450 290 C470 170 560 130 590 110 L590 40 C590 0 580 -60 575 -110" fill="none" stroke="none"/>
  <g id="lima">{tube(LIMA, 12, "art", cap="round")}</g>
  {lab("l-a", -112, 60, ["atheroma in", "the aorta"], (440, 306), "", frm=(60, 110))}
  {lab("l-e", 760, -100, ["emboli:", "stroke"], (640, -120), "bad", frm=(756, -110))}
  {lab("l-n", -112, 700, ["No-touch:", "no clamp, no graft", "sewn to the aorta"], cls="good")}
  {badge("b-s", 760, -130, "less stroke", "#2F7D5B")}
""")

save(140, "Off-pump coronary bypass", "28.5", [
 Q("The question. Which of the following is true regarding outcomes after off-pump coronary bypass?",
   "Which is true regarding **outcomes after OPCAB**?"),
 A("The correct answer is {reveal}C. {state}The no-touch technique on the aorta has been repeatedly shown to reduce stroke.",
   ["Significant results are often achieved even with small cohorts", "OPCAB confers a higher intraoperative risk of stroke", "“No-touch” technique on the aorta has been repeatedly shown to reduce stroke",
    "Atrial fibrillation and hypotension both contribute to intraoperative stroke", "No significant improvement in stroke when high-risk patients are compared"], 2,
   "**No-touch aorta**: repeatedly shown to **reduce stroke**."),
 DIV,
 D("Do not touch the aorta",
   "{a}The ascending aorta of these patients often carries atheroma. {c}A clamp, or a graft sewn to the aorta, can break pieces off. {e}They travel up the neck vessels to the brain: a stroke. {n}The no-touch technique never handles the aorta. No clamp, and every graft takes its blood from a mammary artery. {s}Study after study shows less stroke.",
   svg,
   [show("#q1, #q2, #q3", "a", pop=True, stagger=0.2, note="Atheroma in the ascending aorta and the arch."), show("#l-a", at=0.3),
    show("#clamp", "c", pop=True, note="Clamping or sewing on the aorta dislodges atheroma."), pulse("#q1, #q2", at=0.6, times=2, scale=1.3),
    flow("#fe", "e", until="n", count=5, dur=2.0, color="#25282D", r=7, note="Atheroemboli: the main cause of stroke during the operation."), show("#emb .em", at=0.8, stagger=0.25), show("#l-e", at=1.0), hide("#l-a", dur=0.2),
    hide("#clamp, #l-e", "n", dur=0.4, note="No-touch: the aorta is neither clamped nor sewn."), hide("#emb .em", dur=0.5), show("#l-n", at=0.3), drw("#lima path", at=1.6, dur=1.4),
    show("#b-s", "s", pop=True, note="Repeatedly shown to reduce stroke.")],
   hidden=["#q1", "#q2", "#q3", "#clamp", "#emb .em", "#l-a", "#l-e", "#l-n", "#b-s"]),
 WN("Why not the others? {a}Stroke is uncommon, so small cohorts rarely reach significance. {b}Off-pump surgery does not raise the risk of stroke. {e}And high-risk patients show the clearest benefit.",
    [W("a", "A · small cohorts", "stroke is rare: small studies lack power"), W("b", "B · higher stroke risk", "OPCAB does not raise it"), W("e", "E · high-risk patients", "they benefit the most")]),
 R("Take home. {a}Emboli from the handled aorta cause strokes. {answer}The no-touch technique on the aorta has been repeatedly shown to reduce stroke.",
   [("a", "Handled aorta: **atheroemboli**")],
   "C · **No-touch aorta reduces stroke**"),
])
