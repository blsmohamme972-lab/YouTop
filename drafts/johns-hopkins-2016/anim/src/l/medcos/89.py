from sb import *
from atlas import *

def tip(ident, cx, r, rings):
    o = f'<g id="{ident}"><path d="M{cx} 180 L{cx} {440 - r}" stroke="#565A61" stroke-width="14"/><circle cx="{cx}" cy="440" r="{r}" fill="#8F949B" stroke="#2C2F34" stroke-width="4"/>'
    o += "".join(f'<circle class="{ident}f" cx="{cx}" cy="440" r="{r + k * g}" fill="none" stroke="#E3A33B" stroke-width="{w}" opacity="{op}"/>' for k, (g, w, op) in enumerate(rings, 1))
    return o + '</g>'
svg = SVG("60 120 1200 760", f"""
  <rect x="80" y="500" width="1140" height="200" rx="20" fill="#F0C9B0" opacity=".7"/><text class="s" x="650" y="680" text-anchor="middle">myocardium</text>
  {tip("big", 340, 60, [(26, 3, .4), (26, 3, .3), (26, 2, .2)])}
  {tip("sm", 900, 20, [(14, 6, .95), (14, 5, .8), (14, 4, .6), (14, 3, .4)])}
  <text class="s" x="340" y="160" text-anchor="middle">large tip</text><text class="s" x="900" y="160" text-anchor="middle">small tip</text>
  {lab("l-b", 120, 780, ["current spread out:", "low density"], cls="")}
  {lab("l-s", 760, 780, ["current concentrated:", "captures at lower output"], cls="good")}
""")

save(89, "Smaller tip, lower threshold", "89", [
 Q("The question. What does decreasing the pacemaker electrode tip size do?", "Smaller **electrode tip** results in?"),
 A("The answer is {reveal}A. {state}Lower pacing thresholds.", ["Lower pacing thresholds", "Better sensing", "Shorter battery life", "Less discomfort"], 0, "**Lower thresholds**."),
 DIV,
 D("Current density",
   "{b}A large tip spreads the current over a wide surface, so the density at the tissue is low. {s}A small tip concentrates the same current over a small surface. The density is higher, so the heart is captured at a lower output: a lower pacing threshold. {l}A lower threshold lets the device use less energy, and the battery lasts longer.",
   svg,
   [show("#big", "b", dur=0.6), to(".bigf", at=0.6, scale=1.1, svgOrigin="340 440", dur=0.8, repeat=2, yoyo=True, note="Large tip: low current density."), show("#l-b", at=0.6),
    show("#sm", "s", dur=0.6), to(".smf", at=0.6, scale=1.15, svgOrigin="900 440", dur=0.6, repeat=3, yoyo=True, note="Small tip: high current density."), show("#l-s", at=0.8),
    pulse("#sm", "l", times=2, scale=1.04, note="Lower threshold, longer battery life.")],
   hidden=["#big", "#sm", "#l-b", "#l-s"]),
 WN("{b}A small tip does not improve sensing. {c}It lengthens battery life, not shortens it. {d}And the patient feels no difference.",
    [W("b", "Better sensing", "**No** improvement."), W("c", "Shorter battery life", "**Longer**, if anything."), W("d", "Less discomfort", "No **difference**.")]),
 R("Take home. {a}Concentrate the current, capture more easily. {answer}Lower pacing thresholds.",
   [("a", "Small tip: **lower threshold**")],
   "A · **Lower threshold**"),
])
