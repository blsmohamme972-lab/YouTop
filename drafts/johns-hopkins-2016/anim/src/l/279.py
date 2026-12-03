from sb import *
from atlas import *

PX = 4.4; C = SAX
cav = lambda mm: ring(*C, mm * PX / 2)
svg = SVG("180 130 640 730", f"""
  <g id="lvg">{short_axis(r=50 * PX / 2, pm=False, rv=False)}</g>
  <path id="lim" class="guide" d="M{C[0] - 25 * PX} 170 L{C[0] - 25 * PX} 730 M{C[0] + 25 * PX} 170 L{C[0] + 25 * PX} 730"/>
  <text id="l-lim" class="s" x="{C[0]}" y="156" text-anchor="middle">50 mm</text>
  <line id="cal" stroke="#25282D" stroke-width="5" stroke-linecap="round" x1="{C[0] - 25 * PX}" y1="{C[1]}" x2="{C[0] + 25 * PX}" y2="{C[1]}"/>
  <text id="v1" class="good big" x="500" y="792" text-anchor="middle">End-systole: 30 mm</text>
  <text id="v2" class="big" x="500" y="792" text-anchor="middle">Volume overload: it dilates</text>
  <text id="v3" class="bad big" x="500" y="792" text-anchor="middle">End-systole: 55 mm</text>
  <text id="v4" class="bad" x="500" y="840" text-anchor="middle">operate, even without symptoms</text>
""")
def size(mm, cue=None, dur=0.9, **kw):
    r = mm * PX / 2
    return [to("#cav", cue, attr={"d": cav(mm)}, dur=dur, ease="power2.inOut", **kw), to("#cal", attr={"x1": C[0] - r, "x2": C[0] + r}, dur=dur, ease="power2.inOut")]
grow = lambda s, dur: to("#lvg", scale=s, transformOrigin="50% 50%", svgOrigin=f"{C[0]} {C[1]}", dur=dur, ease="power2.inOut")

save(279, "Intraoperative echocardiography", "56.4", [
 Q("The question. Which of the following is an echocardiographic finding of severe aortic regurgitation?",
   "Which is an echocardiographic finding of **severe aortic regurgitation**?"),
 A("The correct answer is {reveal}A. {state}A left ventricular end-systolic dimension greater than 50 millimetres.",
   ["LV end-systolic dimension >50 mm", "Pressure half-time <300 ms", "Vena contracta >4 mm", "Systolic flow reversal in thoracic aorta", "Proximal regurgitant color jet/LVOT diameter >50 percent"], 0,
   "**LV end-systolic dimension over 50 mm** marks severe aortic regurgitation."),
 DIV,
 D("How small can it squeeze?",
   "{n}A healthy ventricle squeezes down to about 30 millimetres at the end of systole. {v}With a leaking aortic valve, it must take the leak back in with every beat, and it dilates. {s}When it can no longer squeeze below 50 millimetres, the muscle is starting to fail. {o}That is a reason to operate, even with no symptoms.",
   svg,
   [to("#lvg", scale=0.8, svgOrigin=f"{C[0]} {C[1]}", dur=0.01)]
   + size(30, "n", note="Normal: the cavity empties well in systole.") + [show("#v1", at=0.5)]
   + [hide("#v1", "v", dur=0.3), grow(1.0, 1.4)] + size(70, None, 1.4, note="Chronic aortic regurgitation: a volume-loaded, dilated ventricle.") + [show("#v2", at=0.5), show("#lim", at=1.0), show("#l-lim", at=1.0)]
   + [hide("#v2", "s", dur=0.3)] + size(55, None, 1.0, note="End-systolic dimension over 50 mm (or 25 mm/m2).") + [show("#v3", at=0.7), to("#cal", at=0.9, stroke="#E8472A", dur=0.3),
      show("#v4", "o", note="An indication for valve surgery in the asymptomatic patient.")]),
 TB("The other thresholds, corrected",
    "{a}Pressure half-time under 200 milliseconds, not 300. {b}Vena contracta over 6 millimetres. {c}A jet at least 65 percent of the outflow tract. {d}And the flow reversal in the aorta is holodiastolic, not systolic.",
    ["Sign", "Severe when"],
    [ROW(["LV end-systolic dimension", "{-Over 50 mm-}"], None, True), ROW(["Pressure half-time", "Under 200 ms"], "a"), ROW(["Vena contracta", "Over 6 mm"], "b"),
     ROW(["Jet width / LVOT", "65 percent or more"], "c"), ROW(["Aortic flow reversal", "Holodiastolic"], "d")]),
 R("Take home. {a}A ventricle that cannot empty is running out of reserve. {answer}An end-systolic dimension over 50 millimetres.",
   [("a", "Cannot empty: **running out of reserve**")],
   "A · **LV end-systolic dimension over 50 mm**"),
])
