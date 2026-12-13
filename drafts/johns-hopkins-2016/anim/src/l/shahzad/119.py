from sb import *
from atlas import *
from parts import axes

LV = "M60 700 C120 300 180 300 240 480 C300 620 330 620 380 400 C430 220 470 230 520 480 C560 640 600 640 650 420 C700 260 740 300 800 470"
svg = SVG("-190 60 1120 900", axes(40, 760, 860, 120, "time", "blood level") + f"""
  <rect id="win" x="42" y="400" width="816" height="110" fill="#2F7D5B" opacity=".25"/>
  <rect id="tox" x="42" y="130" width="816" height="270" fill="#C0392B" opacity=".12"/>
  <rect id="low" x="42" y="510" width="816" height="248" fill="#8F8A80" opacity=".12"/>
  <text class="s" x="850" y="300" text-anchor="end" style="fill:#C0392B">toxic: kidneys</text>
  <text class="s" x="850" y="470" text-anchor="end" style="fill:#2F7D5B">effective</text>
  <text class="s" x="850" y="680" text-anchor="end">rejection</text>
  <path id="lvl" d="{LV}" fill="none" stroke="#25282D" stroke-width="6" stroke-linecap="round"/>
  {lab("l-w", -170, 900, ["The safe band is narrow: a low therapeutic index"], cls="hl", lh=30)}
  {lab("l-v", -170, 900, ["Absorption varies: levels swing out of the band"], cls="bad", lh=30)}
  {lab("l-t", -170, 900, ["So trough levels are watched closely"], cls="good", lh=30)}
""")

save(119, "Cyclosporine", "119", [
 Q("The question. Which statement about cyclosporine is correct?",
   "Which is correct about **cyclosporine**?"),
 A("The correct answer is {reveal}D. {state}It has a low therapeutic index.",
   ["A 15-amino-acid peptide from Tolypocladium", "Attenuates suppressor T cells", "Causes widespread immunosuppression", "Has a low therapeutic index", "Reduced immunosuppression-induced nephropathy"], 3,
   "A **low therapeutic index**."),
 DIV,
 D("A narrow band",
   "{w}The gap between an effective level of cyclosporine and a toxic one is narrow: it has a low therapeutic index. {v}And absorption varies between patients, so the level can swing out of the band, into rejection below or kidney damage above. {t}That is why trough levels are monitored closely.",
   svg,
   [show("#win", "w", opacity=0.25, dur=0.8, note="Narrow therapeutic window."), show("#l-w", at=0.3),
    drw("#lvl", "v", dur=3.0, ease="none", note="Variable absorption: levels drift out of range."), hide("#l-w", dur=0.2), show("#l-v", at=0.3),
    pulse("#win", "t", times=2, scale=1.0, note="Trough-level monitoring."), hide("#l-v", dur=0.2), show("#l-t", at=0.3)],
   hidden=["#win", "#l-w", "#l-v", "#l-t"]),
 P("The other statements",
   "{a}It is selective: it blocks calcineurin in T cells, and spares suppressor T cells, so the suppression is not widespread. {b}It is nephrotoxic; its benefit came from fewer deaths from infection. {c}And it is an 11-amino-acid peptide, not 15.",
   [I("a", "**Selective**: calcineurin in T cells; spares suppressor T cells"), I("b", "**Nephrotoxic**; fewer infection deaths", tone="bad", icon="alert"), I("c", "**11** amino acids")]),
 R("Take home. {a}Too little rejects, too much poisons the kidney. {answer}Cyclosporine has a low therapeutic index.",
   [("a", "Cyclosporine: **monitor trough levels**")],
   "D · **Low therapeutic index**"),
])
