from sb import *
from atlas import *

CX = 330
Lk, Rk = cusp_d(CX, 640, 78, "leak")
cal = lambda s: f"M{CX - s} 520 L{CX + s} 520 M{CX - s} 496 L{CX - s} 544 M{CX + s} 496 L{CX + s} 544"
item = lambda i, y, n, a, b: (f'<g id="{i}"><circle cx="668" cy="{y - 12}" r="24" fill="#25282D"/><text x="668" y="{y}" text-anchor="middle" style="fill:#F3F0EA">{n}</text>'
                              f'<text x="712" y="{y - 6}">{a}</text><text class="s" x="712" y="{y + 28}">{b}</text></g>')
svg = SVG("60 60 1160 900", f"""
  {DEFS}{root(cx=CX, ident="rt")}
  <path id="cal" d="{cal(128)}" fill="none" stroke="#25282D" stroke-width="5" stroke-linecap="round"/>
  <path id="jet" fill="none" stroke="none" d="M330 590 L330 870"/>
  <text class="mono" x="640" y="170">INDICATIONS</text>
  {item("i1", 260, "1", "Size: about 5 cm", "in Marfan; less in Loeys-Dietz")}{item("i2", 400, "2", "Fast growth", "a root that widens quickly")}
  {item("i3", 540, "3", "Progressive regurgitation", "the valve leaks more and more")}{item("i4", 680, "4", "Family history", "of premature dissection")}
""")
ax = "M200 800 L200 220 M200 800 L1080 800"
band = "M200 640 L1080 360 L1080 560 L200 760 Z"
ch = SVG("60 130 1160 800", f"""
  <path d="{band}" fill="#2E7D66" opacity=".16"/>
  <path d="M200 700 L1080 460" stroke="#2E7D66" stroke-width="5" fill="none"/>
  <path id="z3" d="M200 610 L1080 310" stroke="#D63C20" stroke-width="4" stroke-dasharray="6 12" fill="none"/>
  <path d="{ax}" stroke="#25282D" stroke-width="4" fill="none" stroke-linecap="round"/>
  <text class="mono" x="640" y="860" text-anchor="middle">BODY SIZE</text><text class="mono" transform="translate(150 510) rotate(-90)" text-anchor="middle">ROOT DIAMETER</text>
  <text class="s" x="1094" y="468">average</text><text class="s" x="1094" y="368" style="fill:#2E7D66">+2</text><text class="s" x="1094" y="568" style="fill:#2E7D66">−2</text>
  <g id="l-3"><text class="bad" x="1094" y="318">z = +3</text></g>
  <g id="pt"><circle cx="520" cy="474" r="17" fill="#25282D"/><circle cx="520" cy="474" r="34" fill="none" stroke="#25282D" stroke-width="3"/></g>
  <g id="l-p"><path class="lead" d="M500 450 L420 340"/><circle class="dot" cx="420" cy="340" r="5"/><text class="s" x="250" y="270">eight years old,</text><text class="s" x="250" y="302">z-score just over 3</text></g>
  <g id="l-w"><text class="good big" x="640" y="700" text-anchor="middle">Watch closely</text><text class="s" x="640" y="742" text-anchor="middle">not, by itself, a reason to operate</text></g>
""")

save(385, "Connective tissue disorders", "82.3", [
 Q("The question. Which is not an indication for surgery in patients with connective tissue disorders?",
   "Which is **not an indication** for surgery in **connective tissue disorders**?"),
 A("The answer is {reveal}E. {state}An eight year old patient with a z score over three: that alone is not an indication.",
   ["Marfan syndrome and aortic root size 5 cm", "Bicuspid aortic valve and aneurysm growth rate 12 mm during the last year", "Progressive aortic insufficiency",
    "Family history of premature aortic dissection", "Eight-year old patient with z-score over 3"], 4,
   "A **z-score over 3** alone is **not** an indication."),
 DIV,
 D("What sends the root to surgery",
   "{s}First, size: a root of about five centimetres in Marfan syndrome, and less in Loeys Dietz. {g}Second, speed: a root that grows fast. {r}Third, a valve that leaks more and more. {f}And fourth, a family history of early dissection.",
   svg,
   [show("#cal", "s", note="Absolute size: about 5 cm in Marfan syndrome, less in Loeys-Dietz."), show("#i1", at=0.2),
    to("#rt path", at=0.5, attr={"d": root_d(CX, 640, 78, 160, 100, 120)}, dur=1.6), to("#cal", at=0.5, attr={"d": cal(160)}, dur=1.6), to("#rtlc, #rtrc", at=0.5, opacity=0, dur=0.4),
    show("#i2", "g", note="Rapid growth of the aneurysm."), to("#rt path", at=0.2, attr={"d": root_d(CX, 640, 78, 184, 116, 120)}, dur=1.0), to("#cal", at=0.2, attr={"d": cal(184)}, dur=1.0),
    show("#i3", "r", note="Progressive aortic insufficiency."), to("#rtL path", attr={"d": Lk}, dur=0.9), to("#rtR path", attr={"d": Rk}, dur=0.9), flow("#jet", at=0.6, until="f", count=6, dur=1.2, color="#E8472A", r=9),
    show("#i4", "f", note="A family history of premature aortic dissection.")],
   hidden=["#cal", "#i1", "#i2", "#i3", "#i4"]),
 D("A z-score alone",
   "{z}A z score only says how far the root lies from the average for the child's size. {m}A value just over three, in an eight year old, {n}is a reason to watch closely: not, by itself, a reason to operate.",
   ch,
   [show("#z3", "z", note="The z-score: distance from the mean for body size."), show("#l-3", at=0.3),
    show("#pt", "m", pop=True, note="An eight-year-old with a z-score just over 3."), show("#l-p", at=0.4), pulse("#pt", at=0.8),
    show("#l-w", "n", note="A moderate z-score alone is not an indication for surgery.")],
   hidden=["#z3", "#l-3", "#pt", "#l-p", "#l-w"]),
 R("Take home. {a}Absolute size, the rate of growth, the valve and the family decide. {answer}A z score over three in an eight year old is not, alone, an indication.",
   [("a", "Size, growth, leak, **family history**")],
   "E · **A z-score over 3 alone: no**"),
])
