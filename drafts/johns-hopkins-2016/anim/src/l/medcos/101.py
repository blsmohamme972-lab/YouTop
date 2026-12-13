from sb import *
from atlas import *

COL = lambda i, x, c, t1, t2: (f'<g id="{i}"><path d="M{x} 600 L{x} 330" stroke="{c}" stroke-width="10" stroke-linecap="round"/>'
    f'<path d="M{x} 470 L{x - 60} 400 M{x} 470 L{x + 60} 400 M{x} 380 L{x - 50} 320 M{x} 380 L{x + 50} 320" stroke="{c}" stroke-width="7" stroke-linecap="round"/>'
    f'<text class="s" x="{x}" y="270" text-anchor="middle">{t1}</text><text class="bad" x="{x}" y="230" text-anchor="middle">{t2}</text></g>')
svg = SVG("60 140 1220 760", f"""
  <rect x="100" y="620" width="1140" height="90" rx="20" fill="#CBD0D5" stroke="#767D86" stroke-width="4"/><text class="s" x="670" y="676" text-anchor="middle">blood on the bypass circuit: a foreign surface, and shear</text>
  {COL("c1", 330, "#C0392B", "coagulation", "bleeding")}
  {COL("c2", 670, "#C3952E", "fibrinolysis", "bleeding")}
  {COL("c3", 1010, "#6B4160", "complement", "leak, inflammation")}
""")

save(101, "What bypass sets off", "101", [
 Q("The question. The humoral amplification system activated by cardiopulmonary bypass includes which of these?", "Bypass: the **humoral amplification system** includes?"),
 A("The answer is {reveal}E. {state}The coagulation cascade, the fibrinolytic cascade and complement, all three.",
   ["Coagulation cascade", "Fibrinolytic cascade", "Complement activation", "A and C", "A, B and C"], 4, "**All three**."),
 DIV,
 D("Three cascades at once",
   "{s}On bypass, blood meets foreign surfaces and shear. {a}The coagulation cascade is activated, {b}and the fibrinolytic cascade, {c}and complement, with the kallikrein-kinin system. Together they drive the bleeding, the capillary leak and the inflammation seen after bypass.",
   svg,
   [show("#c1", "a", dur=0.4), drw("#c1 path", at=0.2, dur=1.0, note="Coagulation cascade."),
    show("#c2", "b", dur=0.4), drw("#c2 path", at=0.2, dur=1.0, note="Fibrinolytic cascade."),
    show("#c3", "c", dur=0.4), drw("#c3 path", at=0.2, dur=1.0, note="Complement activation.")],
   hidden=["#c1", "#c2", "#c3"]),
 P("What they cause",
   "{b}Bleeding, from consumed clotting factors and fibrinolysis. {l}A capillary leak. {i}And a whole-body inflammatory response.",
   [I("b", "Bleeding", "", "bad"), I("l", "Capillary leak", "", "bad"), I("i", "Inflammatory response", "", "bad")]),
 R("Take home. {a}Coagulation, fibrinolysis, complement. {answer}A, B and C.",
   [("a", "**Three** cascades on bypass")],
   "E · **A, B and C**"),
])
