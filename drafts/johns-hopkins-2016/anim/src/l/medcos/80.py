from sb import *
from atlas import *
from h4 import h4

AP = lambda i, x, y: f'<g id="{i}"><path d="M{x} {y - 34} L{x} {y + 34}" stroke="#E3A33B" stroke-width="10" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="12" fill="#E3A33B" stroke="#7A5418" stroke-width="3"/></g>'
DELTA = "M-180 820 L-120 820 L-110 800 L-100 820 L-80 820 C-60 812 -50 790 -40 730 L-30 860 L-20 820 L40 820 C60 800 80 800 100 820 L140 820"
svg = SVG("-200 30 1480 900", h4() + AP("p1", 786, 470) + AP("p2", 500, 470) + AP("p3", 210, 470) + f"""
  <path id="fa" d="M720 380 C760 420 786 460 786 500 C786 560 740 620 700 680" fill="none" stroke="none"/>
  <path id="dw" d="{DELTA}" fill="none" stroke="#25282D" stroke-width="4"/>
  {lab("l-1", 870, 520, ["left free wall:", "the most common"], (786, 470), "good")}
  {lab("l-2", 870, 760, ["then posteroseptal,", "right free wall,", "anteroseptal"], (500, 470), "")}
  {lab("l-3", 130, 680, ["a delta wave: the", "ventricle is pre-excited"], cls="hl", anchor="end")}
""")

save(80, "Where the extra pathway lies", "80", [
 Q("The question. In Wolff-Parkinson-White syndrome, where do accessory pathways most commonly lie?", "**WPW**: commonest accessory pathway site?"),
 A("The answer is {reveal}A. {state}The left free wall.", ["Left free wall", "Right free wall", "Posterior septum", "Anterior septum"], 0, "**Left free wall**."),
 DIV,
 D("A bridge across the groove",
   "{a}In Wolff-Parkinson-White syndrome, a strand of muscle bridges the atrioventricular groove and bypasses the node. {d}The ventricle is excited early, giving a delta wave. {l}Most pathways lie in the left free wall; {o}fewer in the posteroseptal region, the right free wall, and the anteroseptal region.",
   svg,
   [show("#p1", "a", pop=True), flow("#fa", at=0.4, count=5, dur=1.4, color="#E3A33B", r=9, note="An accessory pathway bypasses the AV node."),
    drw("#dw", "d", dur=1.4, note="Pre-excitation: a delta wave."), show("#l-3", at=0.8),
    pulse("#p1", "l", times=3, scale=1.3, note="Left free wall: the most common site."), show("#l-1", at=0.4),
    show("#p2", "o", pop=True), show("#p3", at=0.3, pop=True), show("#l-2", at=0.6)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#p1", "#p2", "#p3", "#dw", "#l-1", "#l-2", "#l-3"]),
 P("Treatment then and now",
   "{c}Today a left free wall pathway is usually found by mapping and ablated with a catheter, with a very high cure rate. {s}When this book was written, the pathway was divided surgically, through the heart or from outside it.",
   [I("c", "Catheter ablation", "today's treatment", "good"), I("s", "Surgical division", "the book's era", "")]),
 R("Take home. {a}Most bridges cross on the left. {answer}The left free wall.",
   [("a", "WPW: **left free wall** most often")],
   "A · **Left free wall**"),
])
