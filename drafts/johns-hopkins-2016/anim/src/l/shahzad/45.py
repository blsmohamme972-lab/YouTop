from sb import *
from atlas import *
from parts import badge

BY, BH = 300, 500
G = [(i % 4, i // 4) for i in range(8)]
na = "".join(f'<g id="n{i}"><circle cx="{140 + c * 70}" cy="{730 - r * 60}" r="20" fill="#E6B94F" stroke="#9A7420" stroke-width="3"/><text x="{140 + c * 70}" y="{738 - r * 60}" text-anchor="middle" style="font-size:20px;font-weight:700;fill:#6E5212">Na</text></g>' for i, (c, r) in enumerate(G))
GY, GH = 330, 330
svg = SVG("40 120 960 820", DEFS + f"""
  <rect x="90" y="{BY}" width="320" height="{BH}" rx="20" fill="#FBF9F4" stroke="#8F8A80" stroke-width="5"/>
  <rect id="wat" x="98" y="640" width="304" height="152" rx="14" fill="#C9D4F0"/>{na}
  {badge("b-adh", 110, 200, "ADH keeps acting", "#8E5C80")}
  {gauge("g1", 520, GY, 80, GH, "#E6B94F", "Na⁺", 0.6)}{gauge("g2", 660, GY, 80, GH, "#8E5C80", "K⁺", 0.5)}{gauge("g3", 800, GY, 80, GH, "#C3952E", "urine osm", 0.3)}
  <path id="line" d="M510 {GY + 6 + (GH - 12) * 0.45:.0f} L610 {GY + 6 + (GH - 12) * 0.45:.0f}" stroke="#C0392B" stroke-width="4" stroke-dasharray="8 6"/>
  {lab("l-w", 90, 880, ["water is kept: the serum is diluted"], cls="hl")}
  {lab("l-n", 500, 280, ["Na⁺ below 135"], cls="bad", lh=30)}
  {lab("l-k", 640, 780, ["K⁺: unchanged"], cls="good", lh=30)}
  {lab("l-u", 760, 280, ["urine > 100"], cls="hl", lh=30)}
""")
spread = [to(f"#n{i}", at=0.6, x=c * 5, y=(400 + r * 220 + (c % 2) * 90) - (730 - r * 60), dur=1.6) for i, (c, r) in enumerate(G)]

save(45, "Electrolytes", "45", [
 Q("The question. Which statement about the syndrome of inappropriate antidiuretic hormone secretion is correct?",
   "Which is correct about **SIADH**?"),
 A("The correct answer is {reveal}C. {state}Serum potassium concentration remains unchanged.",
   ["Serum sodium is consistently > 135 mmol/L", "Serum bicarbonate levels are low", "Serum potassium concentration remains unchanged", "The anion gap is increased", "Urinary osmolality is usually < 100 mOsm/kg"], 2,
   "In SIADH, **potassium is unchanged**."),
 DIV,
 D("Too much water",
   "{a}In this syndrome, antidiuretic hormone keeps acting when it should stop. {w}The kidney keeps water, and the serum is diluted. {n}Sodium falls below one hundred and thirty-five. {u}Yet the urine is inappropriately concentrated, above one hundred. {k}Potassium, though, stays the same.",
   svg,
   [show("#b-adh", "a", pop=True, note="Continued ADH secretion or action."),
    to("#wat", "w", attr={"y": 340, "height": 452}, dur=2.0, note="Water retention: dilutional hyponatraemia."), *spread, show("#l-w", at=0.6),
    to("#g1f", "n", attr=gset(GY, GH, 0.3), dur=1.2, note="Serum sodium below 135 mmol/L, osmolality below 280."), show("#line", at=0.2), show("#l-n", at=0.6),
    to("#g3f", "u", attr=gset(GY, GH, 0.75), dur=1.2, note="Inappropriately concentrated urine, above 100 mOsm/kg."), show("#l-u", at=0.6),
    pulse("#g2f", "k", times=2, scale=1.02, note="Potassium generally remains unchanged."), show("#l-k", at=0.3)],
   hidden=["#b-adh", "#line", "#l-w", "#l-n", "#l-k", "#l-u"]),
 WN("Why not the others? {a}Sodium is low, not high. {b}Bicarbonate stays normal. {d}The anion gap falls, because sodium and chloride are diluted together. {e}And the urine is concentrated.",
    [W("a", "A · Na > 135", "it is **below** 135"), W("b", "B · low bicarbonate", "**normal**"), W("d", "D · high anion gap", "**reduced**"), W("e", "E · urine < 100", "**above** 100")]),
 R("Take home. {a}Dilute blood, concentrated urine. {answer}Serum potassium concentration remains unchanged.",
   [("a", "SIADH: **low Na⁺**, K⁺ unchanged")],
   "C · **Potassium unchanged**"),
])
