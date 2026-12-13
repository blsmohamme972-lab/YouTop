from sb import *
from atlas import *
import math

X0, SC, Y0, H = 500, 120, 760, 480
px = lambda z: X0 + z * SC
py = lambda z: Y0 - H * math.exp(-z * z / 2)
def curve(a, b, n=60, closed=False):
    pts = [(px(a + (b - a) * i / n), py(a + (b - a) * i / n)) for i in range(n + 1)]
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    return d + (f" L{px(b):.1f} {Y0} L{px(a):.1f} {Y0} Z" if closed else "")
band = lambda i, a, b, c: f'<path id="{i}" d="{curve(a, b, closed=True)}" fill="{c}"/>'
tick = "".join(f'<path d="M{px(z)} {Y0} L{px(z)} {Y0 + 16}" stroke="#8F8A80" stroke-width="4"/><text class="s" x="{px(z)}" y="{Y0 + 52}" text-anchor="middle">{"μ" if z == 0 else f"{z:+d}σ"}</text>' for z in range(-3, 4))
BR = lambda i, z, y, t, c: f'<g id="{i}"><path d="M{px(-z)} {y} L{px(z)} {y} M{px(-z)} {y - 12} L{px(-z)} {y + 12} M{px(z)} {y - 12} L{px(z)} {y + 12}" stroke="{c}" stroke-width="5"/><text x="{X0}" y="{y - 16}" text-anchor="middle" style="font-size:34px;font-weight:700;fill:{c}">{t}</text></g>'
svg = SVG("60 70 880 830", DEFS + band("b3", -3, 3, "#F1E6CB") + band("b2", -2, 2, "#F6DC93") + band("b1", -1, 1, "#E6B94F") + band("bh", 0, 1, "#C3952E") + f"""
  <path id="cv" d="{curve(-3.6, 3.6)}" fill="none" stroke="#25282D" stroke-width="6"/><path d="M{px(-3.6)} {Y0} L{px(3.6)} {Y0}" stroke="#8F8A80" stroke-width="4"/>{tick}
  {BR("br1", 1, 250, "68.27%", "#9A7420")}{BR("br2", 2, 190, "95.45%", "#C0392B")}{BR("br3", 3, 130, "99.73%", "#25282D")}
  <text id="th" x="{px(0.5)}" y="620" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#FBF9F4">34.1%</text>
""")

save(38, "Statistics", "38", [
 Q("The question. How much of the data in a normal distribution lies within two standard deviations of the mean?",
   "How much of a **normal distribution** lies within **two standard deviations** of the mean?"),
 A("The correct answer is {reveal}D. {state}Ninety-five point four five percent.",
   ["34.1%", "68.27%", "75.3%", "95.45%", "99.73%"], 3,
   "Within 2 SD: **95.45%**."),
 DIV,
 D("Sixty-eight, ninety-five, ninety-nine point seven",
   "{c}A normal distribution is a symmetrical bell around the mean. {a}Within one standard deviation on each side lie sixty-eight percent of the values. {b}Within two, ninety-five point four five percent. {d}Within three, ninety-nine point seven: nearly all. {h}Thirty-four percent is only the slice between the mean and one standard deviation on one side.",
   svg,
   [drw("#cv", "c", dur=1.8, note="The normal (Gaussian) distribution: mean μ, standard deviation σ."),
    show("#b1", "a", dur=0.8, note="±1 SD: 68.27%."), show("#br1", at=0.4),
    show("#b2", "b", dur=0.8, note="±2 SD: 95.45%."), show("#br2", at=0.4), pulse("#br2", at=1.2, times=2, scale=1.04),
    show("#b3", "d", dur=0.8, note="±3 SD: 99.73%."), show("#br3", at=0.4),
    show("#bh", "h", dur=0.6, note="Mean to +1 SD alone: 34.1%."), show("#th", at=0.4)],
   hidden=["#b1", "#b2", "#b3", "#bh", "#br1", "#br2", "#br3", "#th"]),
 P("Three numbers",
   "{a}One standard deviation: sixty-eight. {b}Two: ninety-five. {c}Three: ninety-nine point seven.",
   [I("a", "±1 SD · **68.27%**"), I("b", "±2 SD · **95.45%**", tone="good"), I("c", "±3 SD · **99.73%**")]),
 R("Take home. {a}The empirical rule: sixty-eight, ninety-five, ninety-nine point seven. {answer}Ninety-five point four five percent lies within two standard deviations.",
   [("a", "**68 · 95 · 99.7**")],
   "D · **95.45%**"),
])
