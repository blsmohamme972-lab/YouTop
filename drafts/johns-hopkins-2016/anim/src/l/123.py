from sb import *
from atlas import *
from parts import badge

bag = lambda x, fill, st: f'<rect x="{x}" y="150" width="104" height="150" rx="24" fill="{fill}" stroke="{st}" stroke-width="4"/><path d="M{x + 40} 150 L{x + 40} 128 L{x + 64} 128 L{x + 64} 150" fill="#DDD8CF" stroke="#8F8A80" stroke-width="3"/><path d="M{x + 22} 176 C{x + 18} 210 {x + 20} 250 {x + 26} 276" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".35"/>'
XS = (60, 184, 308, 432)
lines = "".join(tube(f"M{x + 52} 300 C{x + 52} 370 500 360 500 440", 12, "neu") for x in XS) + tube("M712 300 C712 370 500 360 500 440", 12, "neu")
GY, GH = 520, 250
norm = f'<path d="M660 {GY + GH / 2:.0f} L980 {GY + GH / 2:.0f}" class="guide"/><text class="s" x="650" y="{GY + GH / 2 + 8:.0f}" text-anchor="end">normal</text>'
svg = SVG("0 60 1000 860", f"""
  {DEFS}{lines}{"".join(bag(x, "#D9584A", "#8C2B21") for x in XS)}{bag(660, "#DCE8F4", "#7F92D6")}
  <path d="M60 322 L536 322" stroke="#8C2B21" stroke-width="5"/><text x="298" y="110" text-anchor="middle">4 parts blood</text><text x="712" y="110" text-anchor="middle">1 part crystalloid</text>
  <rect x="420" y="440" width="160" height="90" rx="30" fill="#E7A193" stroke="#A9574A" stroke-width="4"/><text class="mono" x="500" y="494" text-anchor="middle">MIX</text>
  {tube("M500 530 L500 640", 14, "art")}
  <path transform="translate(500 700) scale(1.9)" d="M0 -8 C-18 -36 -56 -8 0 38 C56 -8 18 -36 0 -8 Z" fill="#E7A193" stroke="#A9574A" stroke-width="2.5" stroke-linejoin="round"/>
  {"".join(f'<path id="f{i}" d="M{x + 52} 300 C{x + 52} 370 500 360 500 440" fill="none" stroke="none"/>' for i, x in enumerate(XS))}<path id="f4" d="M712 300 C712 370 500 360 500 440" fill="none" stroke="none"/><path id="f5" d="M500 530 L500 700" fill="none" stroke="none"/>
  {norm}{gauge("gk", 680, GY, 76, GH, "#8E5C80", "K", 0.5)}{gauge("gc", 786, GY, 76, GH, "#C3952E", "Ca", 0.5)}{gauge("go", 892, GY, 76, GH, "#5B6EBA", "Osm", 0.5)}
  {badge("a1", 60, 560, "glutamate")}{badge("a2", 60, 620, "aspartate")}
  {lab("l-a", 60, 720, ["amino acids:", "faster recovery"], cls="good")}
""")

save(123, "Blood cardioplegia", "25.3", [
 Q("The question. Which is correct regarding the composition of blood cardioplegia?",
   "Which is correct regarding the **composition** of blood cardioplegia?"),
 A("The correct answer is {reveal}C. {state}Blood cardioplegia may contain amino acid substrates to hasten recovery.",
   ["Has high levels of calcium added to improve contractility", "Is hypoosmolar", "May contain amino acid substrates to hasten recovery",
    "Has low levels of potassium to prevent systemic hyperkalemia", "Typically consists of one part blood and one part crystalloid"], 2,
   "It may contain **amino acids** to hasten recovery."),
 DIV,
 D("The recipe",
   "{m}Blood cardioplegia is usually mixed as 4 parts of blood to 1 part of crystalloid. {k}Its potassium is high: that is what arrests the heart. {c}Its calcium is kept low. {o}And it is slightly hyperosmolar, not hypo-osmolar. {a}Amino acid substrates, glutamate and aspartate, may be added to hasten metabolic recovery.",
   svg,
   [flow("#f0", "m", until="a", count=2, dur=1.6, color="#D9584A", r=8, note="Four parts of blood to one part of crystalloid."), flow("#f1", at=0.2, until="a", count=2, dur=1.6, color="#D9584A", r=8), flow("#f2", at=0.4, until="a", count=2, dur=1.6, color="#D9584A", r=8), flow("#f3", at=0.6, until="a", count=2, dur=1.6, color="#D9584A", r=8), flow("#f4", at=0.3, until="a", count=2, dur=1.6, color="#7FA8DB", r=8),
    to("#gkf", "k", attr=gset(GY, GH, 0.95), dur=1.0, note="High potassium: this is what arrests the heart."), pulse("#gkf", at=1.0),
    to("#gcf", "c", attr=gset(GY, GH, 0.2), dur=1.0, note="Low calcium."),
    to("#gof", "o", attr=gset(GY, GH, 0.66), dur=1.0, note="Slightly hyperosmolar, not hypo-osmolar."),
    show("#a1, #a2", "a", pop=True, stagger=0.4, note="Amino acid substrates may be added to hasten metabolic recovery."), show("#l-a", at=0.8), flow("#f5", count=5, dur=1.4, color="#D9584A", r=8)],
   hidden=["#a1", "#a2", "#l-a"]),
 WN("{a}Calcium is low, not high. {b}The solution is slightly hyperosmolar. {d}Potassium is high, to arrest the heart. {e}And the ratio is 4 to 1, not 1 to 1.",
    [W("a", 0, "Calcium is **low**"), W("b", 1, "Slightly **hyper**osmolar"), W("d", 3, "Potassium is **high**"), W("e", 4, "**4 to 1**, blood to crystalloid")]),
 R("Take home. {a}Four to one, high potassium, low calcium, slightly hyperosmolar. {answer}It may contain amino acid substrates to hasten recovery.",
   [("a", "**4:1**, high K, low Ca, hyperosmolar")],
   "C · **Amino acid substrates** hasten recovery"),
])
