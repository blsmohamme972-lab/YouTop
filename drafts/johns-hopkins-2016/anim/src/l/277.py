from sb import *
from atlas import *

N = dict(s="M110 800 Q180 640 250 800", d="M250 800 Q320 680 390 800", a="M390 800 Q420 846 450 800 L560 800")
H = dict(s="M110 800 Q180 740 250 800", d="M250 800 Q320 620 390 800", a="M390 800 Q440 908 490 800 L560 800")
view, T = inset(heart(), (520, 276, 370, 300), (60, 40), 2.1)
P = lambda d: tr(d, T)
svg = SVG("0 0 900 960", f"""
  {view}
  <path id="fw" fill="none" stroke="none" d="{P('M850 368 L720 372 C670 380 648 420 644 560')}"/><path id="bk" fill="none" stroke="none" d="{P('M700 372 L860 366')}"/>
  <text class="s" x="{T(680, 0)[0]:.0f}" y="{T(0, 348)[1]:.0f}" text-anchor="middle">left atrium</text>
  <path class="axis" d="M110 690 L110 900 M110 800 L580 800"/>
  <path id="ps" class="ln-sysB" stroke-width="7" fill="none" d="{N['s']}"/><path id="pd" class="ln-sysB" stroke-width="7" fill="none" d="{N['d']}"/><path id="pa" class="ln-accent" stroke-width="7" fill="none" d="{N['a']}"/>
  <text id="ts" x="180" y="712" text-anchor="middle">S</text><text id="td" x="320" y="712" text-anchor="middle">D</text><text id="ta" class="bad" x="436" y="940" text-anchor="middle">PVa</text>
  <g id="l-n"><text class="s" x="610" y="750">normal:</text><text class="s" x="610" y="784">S at least D,</text><text class="s" x="610" y="818">small PVa</text></g>
  <g id="l-h"><text class="bad" x="610" y="750">high pressure:</text><text class="bad" x="610" y="790">S below D,</text><text class="bad" x="610" y="830">PVa larger, longer</text></g>
""")

save(277, "Intraoperative echocardiography", "56.2", [
 Q("The question. Which is true regarding pulmonary vein flow on echocardiography?",
   "Which is true regarding **pulmonary vein flow** on echocardiography?"),
 A("The correct answer is {reveal}B. {state}The P V a wave is related to left atrial contraction.",
   ["There are five velocities", "PVa is related to left atrial contraction", "Systolic velocity peak greater than diastolic peak suggests elevated left atrial pressures",
    "Duration and peak PVa velocity are decreased in the setting of high filling pressures", "Mitral A wave duration greater than PVa duration indicates high left atrial pressures"], 1,
   "**PVa** is the reversal wave of **left atrial contraction**."),
 DIV,
 D("Two waves in, one wave back",
   "{s}In systole, blood runs from the pulmonary veins into the atrium: the S wave. {d}In diastole it runs on into the ventricle: the D wave. {a}Then the atrium contracts. Most blood goes forward, but a little is pushed back into the veins: P V a. {h}When filling pressures are high, S falls below D, and P V a grows larger and longer.",
   svg,
   [flow("#fw", "s", count=4, dur=1.3, color="#FBF9F4", r=10, note="S: forward flow in ventricular systole."), drw("#ps", dur=1.0), show("#ts", at=0.5),
    flow("#fw", "d", count=4, dur=1.3, color="#FBF9F4", r=10, note="D: forward flow in early diastole."), drw("#pd", dur=1.0), show("#td", at=0.5),
    to("#la, #lac", "a", scale=0.93, transformOrigin="50% 50%", dur=0.4, repeat=1, yoyo=True, note="PVa: atrial contraction sends a small wave backwards."), flow("#bk", at=0.2, count=2, dur=0.9, color="#E8472A", r=10),
    drw("#pa", at=0.3, dur=0.8), show("#ta", at=0.6), show("#l-n", at=1.4),
    hide("#l-n", "h", dur=0.3), to("#ps", attr={"d": H["s"]}, dur=1.2, note="High filling pressure: blunted S, large and long PVa."), to("#pd", attr={"d": H["d"]}, dur=1.2), to("#pa", attr={"d": H["a"]}, dur=1.2), show("#l-h", at=0.8)]),
 WN("{a}There are three waves, not five. {c}S greater than D is the normal pattern. {d}High pressures make P V a larger and longer, not smaller. {e}And it is P V a outlasting the mitral A wave that signals high pressure.",
    [W("a", 0, "Three waves: **S, D, PVa**"), W("c", 2, "S above D is **normal**"), W("d", 3, "PVa becomes **larger and longer**"), W("e", 4, "**PVa longer than mitral A** means high pressure")]),
 R("Take home. {a}S and D go forward; the atrial kick sends P V a back. {answer}P V a is related to left atrial contraction.",
   [("a", "S and D forward, **PVa backward**")],
   "B · **PVa = left atrial contraction**"),
])
