from sb import *
from atlas import *

CA = "M160 730 C260 600 300 520 380 500 L700 478 C780 470 840 380 880 260"
CP = "M160 716 C260 640 300 610 380 584 L700 330 C780 270 840 226 880 196"
co2 = lambda i, x, y: f'<g id="{i}"><rect x="{x}" y="{y}" width="104" height="46" rx="23" fill="#8E5C80"/><text x="{x + 52}" y="{y + 32}" text-anchor="middle" style="fill:#FBF9F4;font-size:26px;font-weight:600">CO2</text></g>'
svg = SVG("0 60 1000 860", f"""
  {DEFS}<path class="axis" d="M160 200 L160 760 L920 760"/>
  <text class="s" x="176" y="220">cerebral blood flow</text><text class="s" x="920" y="806" text-anchor="end">perfusion pressure</text>
  <path id="cv" class="curve" style="stroke-width:9" d="{CA}"/>
  <circle id="dot" cx="400" cy="498" r="17" fill="#E8472A" stroke="#8E2B1A" stroke-width="4"/>
  <g id="ves"><circle cx="800" cy="630" r="74" fill="#D9584A" stroke="#8C2B21" stroke-width="5"/><circle id="lum" cx="800" cy="630" r="30" fill="#F7DAD3" stroke="#8C2B21" stroke-width="4"/><text class="s" x="800" y="742" text-anchor="middle">cerebral arteriole</text></g>
  {co2("c1", 190, 250)}{co2("c2", 310, 250)}
  <g id="emb">{"".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#25282D"/>' for x, y in ((782, 618), (806, 640), (818, 612), (792, 650), (770, 640)))}</g>
  {lab("l-a", 60, 120, "Alpha-stat: pH 7.40 read at 37 °C, no CO2 added", cls="good")}
  {lab("l-p", 60, 120, "pH-stat: CO2 added to hold 7.40 at the cold temperature", cls="bad")}
  {lab("l-f", 420, 440, "flow stays level", cls="good s")}
  {lab("l-l", 330, 420, ["flow follows", "pressure"], cls="bad s", lh=30)}
""")

save(120, "Acid-base on bypass", "24.5", [
 Q("The question. Which is true regarding alpha-stat management?",
   "Which is true regarding **alpha-stat** management?"),
 A("The correct answer is {reveal}C. {state}Alpha-stat management preserves autoregulation of cerebral blood flow.",
   ["pH of 7.40 at 28°C", "Increased cerebral blood flow", "Autoregulation of cerebral blood flow", "Increased administration of CO2 during cooling", "Increased cerebral microembolization"], 2,
   "Alpha-stat keeps **autoregulation** of cerebral blood flow."),
 DIV,
 D("Flow that holds, flow that follows",
   "{a}In alpha-stat management, the blood gas is read at 37 degrees and kept at a pH of 7.40. No carbon dioxide is added during cooling. {p}Cerebral vessels keep their tone, so as the perfusion pressure changes, the flow stays level, matched to the brain's metabolism: autoregulation. {h}pH-stat adds carbon dioxide, to hold 7.40 at the patient's real temperature. The vessels dilate. {l}Flow rises and simply follows the pressure, and it carries more microemboli to the brain.",
   svg,
   [drw("#cv", "a", dur=1.6, note="Alpha-stat: pH 7.40 measured at 37 degrees, no carbon dioxide added."), show("#l-a"), show("#dot", at=1.4, pop=True),
    to("#dot", "p", attr={"cx": 690, "cy": 479}, dur=1.6, repeat=3, yoyo=True, ease="sine.inOut", note="Autoregulation is preserved: flow stays matched to cerebral metabolism."), show("#l-f", at=0.4), pulse("#ves", at=0.6),
    hide("#l-a", "h", dur=0.2), hide("#l-f", dur=0.2), show("#l-p"), show("#c1, #c2", pop=True, stagger=0.25, note="pH-stat: carbon dioxide is added; cerebral vessels dilate."), to("#lum", at=0.8, attr={"r": 56}, dur=1.2),
    to("#cv", "l", attr={"d": CP}, dur=1.4, note="Flow rises and becomes pressure dependent; more microemboli reach the brain."), to("#dot", attr={"cx": 400, "cy": 568}, dur=1.4), to("#dot", at=1.5, attr={"cx": 690, "cy": 338}, dur=1.6, repeat=1, yoyo=True, ease="sine.inOut"), show("#l-l", at=1.0), show("#emb", at=1.6, stagger=0.15)],
   hidden=["#dot", "#c1", "#c2", "#emb", "#l-a", "#l-p", "#l-f", "#l-l"]),
 CMP("Two strategies",
     "{a}Alpha-stat: no added carbon dioxide, autoregulation kept, fewer emboli. {b}pH-stat: added carbon dioxide, more cerebral flow, autoregulation lost, more emboli.",
     SIDE("a", "Alpha-stat", "good", ["pH 7.40 read at 37 °C", "Autoregulation preserved", "Fewer microemboli"]),
     SIDE("b", "pH-stat", "bad", ["CO2 added while cooling", "Higher cerebral flow", "Autoregulation lost"])),
 R("Take home. {a}Alpha-stat adds no carbon dioxide, and the brain keeps control of its own flow. {answer}Autoregulation of cerebral blood flow.",
   [("a", "pH-stat: **more flow, more emboli**")],
   "C · **Autoregulation** of cerebral blood flow"),
])
