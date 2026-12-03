from sb import *
from atlas import *
import math

C = (450, 440)
def tri(r): return "M" + " L".join(f"{C[0] + r * math.cos(math.radians(a)):.0f} {C[1] - r * math.sin(math.radians(a)):.0f}" for a in (90, 210, 330)) + " Z"
comm = " ".join(f"M{C[0]} {C[1]} L{C[0] + 232 * math.cos(math.radians(a)):.0f} {C[1] - 232 * math.sin(math.radians(a)):.0f}" for a in (90, 210, 330))
calc = "".join(f'<circle class="sysA" cx="{C[0] + r * math.cos(math.radians(a)):.0f}" cy="{C[1] - r * math.sin(math.radians(a)):.0f}" r="{s}"/>'
               for a, r, s in ((30, 150, 26), (10, 110, 16), (55, 120, 14), (150, 150, 24), (170, 105, 15), (130, 118, 16), (270, 150, 26), (250, 112, 15), (292, 118, 16)))
svg = SVG("0 0 900 900", f"""
  <text class="mono" x="450" y="110" text-anchor="middle">AORTIC VALVE, SEEN FROM ABOVE</text>
  {DEFS}{ground(450, 716, 250, 22)}{cel(ring(C[0], C[1], 262), "wall", hatch=True)}{cel(ring(C[0], C[1], 232), "tissue", dx=-7, dy=-8)}
  <path class="thin" d="{comm}"/>{calc}
  <path id="or" class="red" d="{tri(34)}"/>
  <circle id="bal" class="sysC" style="fill-opacity:.8" cx="{C[0]}" cy="{C[1]}" r="20"/>
  <g id="l-ca"><path class="lead" d="M590 330 L700 250"/><text class="hl" x="706" y="240">calcium</text></g>
  <text id="a0" class="bad big" x="450" y="790" text-anchor="middle">valve area about 0.6 cm2</text>
  <text id="a1" class="good big" x="450" y="790" text-anchor="middle">about 0.9 cm2: a modest gain</text>
  <text id="a2" class="bad big" x="450" y="790" text-anchor="middle">narrow again within months</text>
""")

save(273, "Balloon aortic valvuloplasty", "55.3", [
 Q("The question. Which of the following is an indication for percutaneous balloon aortic valvuloplasty?",
   "Which is an indication for **percutaneous balloon aortic valvuloplasty**?"),
 A("The correct answer is {reveal}D: A and C. {state}A bridge to surgery in an unstable patient, and palliation in a patient who cannot have surgery.",
   ["Bridge to surgery in an unstable patient with severe aortic stenosis and heart failure", "Octogenarians or nonagenarians who have severe aortic stenosis",
    "Palliation in critical aortic stenosis when surgery is ruled out by comorbidities", "A and C", "All of the above"], 3,
   "Balloon valvuloplasty: a **bridge to surgery**, or **palliation**. Not for age alone."),
 DIV,
 D("A crack, not a cure",
   "{s}In severe aortic stenosis, calcium holds the three cusps almost shut. {b}A balloon is inflated across the valve, and cracks the calcium. {g}The opening is wider, but only a little. {r}And within months the valve narrows again.",
   svg,
   [show("#a0", "s", note="Calcific aortic stenosis: a fixed, narrow orifice."), show("#l-ca", at=0.4),
    show("#bal", "b", dur=0.3, note="The balloon splits calcium and stretches the annulus."), to("#bal", attr={"r": 118}, dur=1.0, ease="back.out(1.4)"), to("#or", at=0.3, attr={"d": tri(100)}, dur=1.0), hide("#l-ca", dur=0.3),
    hide("#bal", "g", dur=0.5), to("#or", attr={"d": tri(82)}, dur=0.6), hide("#a0", dur=0.3), show("#a1", at=0.4, note="A modest gain in valve area."),
    to("#or", "r", attr={"d": tri(44)}, dur=2.2, ease="power1.inOut", note="Restenosis within 6 to 12 months."), hide("#a1", dur=0.3), show("#a2", at=1.0)]),
 TB("So who gets a balloon?",
    "{a}An unstable patient in heart failure: a bridge, until surgery is safe. {b}A patient who can never have surgery: palliation. {c}But age alone is no reason. A fit patient of 85 is offered a new valve, surgical or transcatheter.",
    ["Patient", "Balloon?"],
    [ROW(["Unstable, heart failure: bridge to surgery", "{+Yes+}"], "a"), ROW(["Not a surgical candidate: palliation", "{+Yes+}"], "b"), ROW(["Old, but fit", "{-No: valve replacement-}"], "c", True)]),
 R("Take home. {a}The balloon buys time; it does not last. {answer}A bridge to surgery, or palliation: A and C.",
   [("a", "It **buys time**; the result does not last")],
   "D · **A and C**"),
])
