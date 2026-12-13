from sb import *
from atlas import *

cell = lambda i, x, y, t, aff: f'<g id="{i}"><rect x="{x}" y="{y}" width="200" height="140" rx="12" fill="{"#E3CFE0" if aff else "#FBF9F4"}" stroke="#8F8A80" stroke-width="4"/><text x="{x + 100}" y="{y + 88}" text-anchor="middle" style="font-size:52px;font-weight:700;fill:{"#6B4160" if aff else "#8F8A80"}">{t}</text></g>'
hd = lambda x, y, t, c: f'<text x="{x}" y="{y}" text-anchor="middle" style="font-size:52px;font-weight:700;fill:{c}">{t}</text>'
svg = SVG("0 60 1000 880", DEFS + person(110, 560, "fa", "mix", 280) + f"""
  <text class="s" x="110" y="600" text-anchor="middle">father, Marfan</text>
  <g id="top">{hd(520, 270, "M", "#C0392B")}{hd(720, 270, "m", "#8F8A80")}<text class="s" x="620" y="210" text-anchor="middle">from the father</text></g>
  <g id="side">{hd(360, 380, "m", "#8F8A80")}{hd(360, 540, "m", "#8F8A80")}<text class="s" x="360" y="640" text-anchor="middle">from the</text><text class="s" x="360" y="672" text-anchor="middle">mother</text></g>
  {cell("c1", 420, 310, "Mm", 1)}{cell("c2", 620, 310, "mm", 0)}{cell("c3", 420, 470, "Mm", 1)}{cell("c4", 620, 470, "mm", 0)}
  {lab("l-d", 420, 700, ["one copy is enough:", "dominant"], cls="hl", lh=34)}
  {lab("l-r", 420, 700, ["2 of 4 squares:", "his son's chance is 1 in 2"], cls="good", lh=34)}
""")

save(55, "Marfan syndrome", "55", [
 Q("The question. A thirty-eight-year-old man with Marfan syndrome had his ascending aorta replaced for dissection. Which statement is correct?",
   "A man with **Marfan syndrome** after root replacement. Which is correct?"),
 A("The correct answer is {reveal}A. {state}The chance of his only son inheriting Marfan syndrome is likely to be fifty percent.",
   ["His son's chance of inheriting MFS is likely 50%", "An FBN1 mutation is always detected", "Spontaneous mutations cause most cases",
    "The diagnosis is easy from early childhood", "With a family history, 2 major manifestations are required"], 0,
   "Autosomal dominant: **50%** for each child."),
 DIV,
 D("Half the squares",
   "{d}Marfan syndrome is autosomal dominant. The father carries one faulty copy, M, and one normal copy. The mother gives only normal copies. {r}Of the four possible children, two carry the faulty copy. So each child, including his son, has a one in two chance.",
   svg,
   [show("#fa", "d", dur=0.6, note="Autosomal dominant: one mutant FBN1 allele causes disease."), show("#top", at=0.4), show("#side", at=0.8), show("#l-d", at=0.6),
    show("#c1, #c2, #c3, #c4", "r", pop=True, stagger=0.3, note="Each child has a 50% risk."), pulse("#c1, #c3", at=1.6, times=2, scale=1.04), hide("#l-d", dur=0.2), show("#l-r", at=1.4)],
   hidden=["#fa", "#top", "#side", "#c1", "#c2", "#c3", "#c4", "#l-d", "#l-r"]),
 WN("Why not the others? {b}Testing finds no mutation in ten to thirty percent. {c}Only about a quarter are new mutations. {d}Some features appear only in adolescence. {e}And with a family history, one major criterion and a second organ are enough.",
    [W("b", "B · mutation always found", "**10-30%** have none found"), W("c", "C · mostly spontaneous", "about **25%**"), W("d", "D · easy in childhood", "often **difficult**"), W("e", "E · 2 major needed", "**1** major + another organ")]),
 R("Take home. {a}One faulty copy is enough. {answer}His only son has a fifty percent chance of inheriting Marfan syndrome.",
   [("a", "Dominant: **1 in 2**")],
   "A · **50%** for his son"),
])
