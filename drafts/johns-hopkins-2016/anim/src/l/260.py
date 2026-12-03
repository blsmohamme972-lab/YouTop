from sb import *

X = lambda v: 140 + (v - 40) * 3.2
Y = lambda p: 720 - p * 3.8
def loop(edv, esv):
    e, s = X(edv), X(esv); m = (e + s) / 2
    return f"M{e:.0f} {Y(15):.0f} L{e:.0f} {Y(80):.0f} Q{m:.0f} {Y(128):.0f} {s:.0f} {Y(105):.0f} L{s:.0f} {Y(8):.0f} Q{m:.0f} {Y(5):.0f} {e:.0f} {Y(15):.0f} Z"
B, Af = (250, 180), (165, 100)
def guide(i, v, name):
    return f'<g id="{i}"><path class="guide" d="M{X(v):.0f} {Y(12):.0f} L{X(v):.0f} 720"/><circle class="dot" cx="{X(v):.0f}" cy="720" r="7"/><text x="{X(v):.0f}" y="772" text-anchor="middle">{name}</text></g>'
svg = SVG("0 0 900 860", f"""
  <text class="mono" x="450" y="70" text-anchor="middle">LEFT VENTRICLE: PRESSURE AND VOLUME IN ONE BEAT</text>
  <path class="axis" d="M140 150 L140 720 L850 720"/>
  <text class="s" x="140" y="130" text-anchor="middle">pressure</text><text class="s" x="850" y="816" text-anchor="end">volume</text>
  <path id="ghost" class="guide" fill="none" d="{loop(*B)}"/>
  <path id="lp" class="sysC" style="fill-opacity:.45" d="{loop(*B)}"/>
  {guide("gE", B[0], "EDV")}{guide("gS", B[1], "ESV")}
  <text id="l-b" x="{(X(B[0]) + X(B[1])) / 2:.0f}" y="205" text-anchor="middle">EF about 30%</text>
  <text id="l-a" class="good big" x="{(X(Af[0]) + X(Af[1])) / 2:.0f}" y="205" text-anchor="middle">EF about 40%</text>
  <text id="l-g" class="s" x="{(X(B[0]) + X(B[1])) / 2 + 20:.0f}" y="540" text-anchor="middle">before</text>
""")
dx = lambda k: X(Af[k]) - X(B[k])

save(260, "Surgical ventricular restoration", "52.5", [
 Q("The question. Physiologic changes after surgical ventricular restoration include which of the following?",
   "**Physiologic changes** following **SVR** include which of the following?"),
 A("The correct answer is {reveal}A. {state}Both the end-systolic and the end-diastolic volume of the left ventricle decrease.",
   ["Decrease in both LV end-systolic and end-diastolic volumes", "No change in LV ejection fraction", "Increase in plasma norepinephrine",
    "Reduced LV torsional mechanics", "Reduced peak filling rates"], 0,
   "After restoration, **end-systolic and end-diastolic volumes both decrease**."),
 DIV,
 D("The loop moves left",
   "{n}Follow one heartbeat as a loop of pressure against volume. Before surgery the ventricle is large, so the loop sits far to the right. {s}Restoration takes the scar out of the cavity, and the whole loop shifts left: both volumes fall. {ef}End-systolic volume falls the most, so the ejection fraction rises.",
   svg,
   [show("#lp", "n", note="Before: a dilated ventricle, large volumes."), flow("#lp", at=0.4, until="s", count=1, dur=2.4, color="#25282D", r=9),
    show("#gE", at=1.0), show("#gS", at=1.3), show("#l-b", at=1.8),
    show("#ghost", "s", dur=0.3), show("#l-g", dur=0.3), hide("#l-b", dur=0.3),
    to("#lp", attr={"d": loop(*Af)}, dur=1.8, ease="power2.inOut", note="After: end-diastolic and end-systolic volume both smaller."),
    to("#gE", x=dx(0), dur=1.8, ease="power2.inOut"), to("#gS", x=dx(1), dur=1.8, ease="power2.inOut"),
    show("#l-a", "ef", note="Ejection fraction rises by about 10 points.")]),
 WN("{b}So the ejection fraction does change: it rises. {c}As heart failure eases, plasma norepinephrine falls. {d}Torsion improves with the restored shape, {e}and the ventricle fills faster, not slower.",
    [W("b", 1, "Ejection fraction **rises**"), W("c", 2, "Norepinephrine **falls**"), W("d", 3, "Torsion **improves**"), W("e", 4, "Peak filling rate **improves**")]),
 R("Take home. {a}A smaller, better shaped ventricle works better in every measure. {answer}End-systolic and end-diastolic volumes both decrease.",
   [("a", "Volumes down, **ejection fraction up**, neurohormones down")],
   "A · **Both volumes decrease**"),
])
