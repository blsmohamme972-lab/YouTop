from sb import *
from atlas import *
from h4 import h4
from pace import gen, lead, LEAD_V
from parts import ecg

L = lambda i, x, t, sub: f'<g id="{i}"><text x="{x}" y="160" text-anchor="middle" style="font-size:120px;font-weight:800;fill:#2D6CB0">{t}</text><text class="s" x="{x}" y="210" text-anchor="middle">{sub}</text></g>'
svg = SVG("-200 30 1480 900", h4() + gen() + lead("lv", LEAD_V) + L("c1", 920, "V", "paces") + L("c2", 1060, "V", "senses") + L("c3", 1200, "I", "inhibited") + f"""
  <path id="own" d="{ecg(870, 560, 380, 3)}" fill="none" stroke="#2F7D5B" stroke-width="4"/>
  {lab("l-i", 870, 680, ["its own beat sensed:", "the pacer holds back"], cls="good")}
""")

save(91, "The VVI code", "91", [
 Q("The question. In the ICHD code, how is a ventricular inhibited demand pacemaker designated?", "Ventricular inhibited demand pacer: **ICHD code**?"),
 A("The answer is {reveal}B. {state}VVI.", ["DVI", "VVI", "VOO", "VDD"], 1, "**VVI**."),
 DIV,
 D("Three letters",
   "{a}The code gives, in order, the chamber paced, the chamber sensed, and the response to a sensed beat. {v}This pacemaker paces the ventricle, V, {s}senses the ventricle, V, {i}and is inhibited, I, when it senses the heart's own beat.",
   svg,
   [show("#gen", "a", dur=0.4), show("#lv", at=0.3, dur=0.8),
    show("#c1", "v", pop=True, note="First letter: chamber paced."), show("#c2", "s", pop=True, note="Second letter: chamber sensed."),
    show("#c3", "i", pop=True, note="Third letter: response."), drw("#own", at=0.4, dur=1.4), show("#l-i", at=1.0)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#gen", "#lv", "#c1", "#c2", "#c3", "#own", "#l-i"]),
 TB("The other codes",
   "{o}VOO paces the ventricle at a fixed rate, sensing nothing. {d}DVI paces both chambers, but senses only the ventricle. {e}VDD paces the ventricle and senses both chambers.",
   ["Code", "Paces · senses · response"],
   [ROW(["VOO", "V · none · none (fixed rate)"], "o"), ROW(["DVI", "Both · V · inhibited"], "d"), ROW(["VDD", "V · both · dual"], "e"), ROW(["VVI", "V · V · inhibited"], hi=True)]),
 R("Take home. {a}First the chamber paced, then the chamber sensed, then the response. {answer}VVI.",
   [("a", "**V** paced, **V** sensed, **I**nhibited")],
   "B · **VVI**"),
])
