from sb import *
from atlas import *

view, T = inset(heart("dorv"), (330, 330, 310, 300), (200, 50), 2.3)
P = lambda d: tr(d, T)
X = lambda x, y: f'x="{T(x, y)[0]:.0f}" y="{T(x, y)[1]:.0f}"'
svg = SVG("-60 30 1000 900", f"""
  {view}
  <path id="fa" fill="none" stroke="none" d="{P('M420 600 C420 540 424 480 424 430 L428 340')}"/><path id="fp" fill="none" stroke="none" d="{P('M440 600 C452 540 470 470 478 404 L500 340')}"/>
  <path id="fv" fill="none" stroke="none" d="{P('M600 600 C560 560 520 540 470 530 C436 510 426 470 424 430 L428 340')}"/>
  <g id="conA"><path d="{P('M397 434 L396 492 M449 430 L453 474')}" fill="none" stroke="#E6B94F" stroke-width="16" stroke-linecap="round"/></g>
  <g id="conP"><path d="{P('M462 408 L457 470 M493 410 L472 500')}" fill="none" stroke="#E6B94F" stroke-width="16" stroke-linecap="round"/></g>
  <text class="s" {X(424, 352)} text-anchor="middle">aorta</text>
  <g id="l-c"><path class="lead" d="M{T(397, 470)[0]:.0f} {T(397, 470)[1]:.0f} L170 400"/><circle class="dot" cx="170" cy="400" r="5"/><text class="s" x="158" y="344" text-anchor="end">a conus</text><text class="s" x="158" y="376" text-anchor="end">under each</text><text class="s" x="158" y="408" text-anchor="end">valve</text></g>
  <g id="l-m"><path class="lead" d="M{T(612, 520)[0]:.0f} {T(612, 520)[1]:.0f} L700 770"/><circle class="dot" cx="700" cy="770" r="5"/><text class="s" x="560" y="806">mitral valve: far from both</text></g>
  <g id="l-n"><text class="good big" x="-50" y="890">Bilateral coni: over 75 percent</text></g>
""")

save(337, "Double outlet right ventricle", "71.2", [
 Q("The question. Which is correct regarding the ventricular septal defect in double outlet right ventricle?",
   "Which is correct regarding the **VSD in DORV**?"),
 A("The correct answer is {reveal}B. {state}Bilateral coni are present in over seventy five percent of patients with a subaortic defect.",
   ["Subaortic VSD is the least common type", "Bilateral coni are present in over 75 percent of patients with a subaortic VSD", "A doubly committed VSD is associated with the Taussig-Bing heart",
    "A subpulmonic VSD is associated with pulmonary stenosis and is restrictive", "Noncommitted VSDs are associated with DORV and partial AV canal defects"], 1,
   "**Bilateral coni** in over 75 percent with a subaortic VSD."),
 DIV,
 D("Two arteries, two funnels",
   "{b}In double outlet right ventricle, both great arteries leave the right ventricle. {c}Each usually stands on its own ring of muscle, a conus. {m}So neither valve touches the mitral valve. {v}The left ventricle empties through the defect, here just under the aorta.",
   svg,
   [flow("#fa", "b", until="c", count=4, dur=1.6, color="#FBF9F4", r=9, note="Both great arteries arise from the right ventricle."), flow("#fp", at=0.3, until="c", count=4, dur=1.6, color="#FBF9F4", r=9),
    show("#conA", "c", note="A muscular conus (infundibulum) under each semilunar valve."), show("#conP", at=0.4), show("#l-c", at=0.6),
    pulse("#mv", "m", note="No fibrous continuity with the mitral valve."), show("#l-m"),
    pulse("#vsd", "v", note="Subaortic VSD: the commonest type."), flow("#fv", at=0.4, count=5, dur=2.0, color="#F08A7B", r=9), show("#l-n", at=1.2)],
   hidden=["#conA", "#conP", "#l-c", "#l-m", "#l-n"]),
 WN("{a}The subaortic defect is the most common type, not the least. {c}The Taussig Bing heart has a subpulmonary defect. {e}And noncommitted defects go with complete, not partial, canal defects.",
    [W("a", 0, "Subaortic VSD is the **most common**"), W("c", 2, "Taussig-Bing: **subpulmonary** VSD"), W("e", 4, "Noncommitted VSD: **complete** AV canal")]),
 R("Take home. {a}Two great arteries on two muscular funnels. {answer}Bilateral coni are present in over seventy five percent with a subaortic defect.",
   [("a", "Both arteries from the RV, **each on a conus**")],
   "B · **Bilateral coni in over 75 percent**"),
])
