from sb import *
from atlas import *

cav = lambda r, rt=None: ring(*SAX, r, rt)
GR = [("g1", "Normal: thickens over 30%", "good big", cav(108), "Normal: the wall moves in and thickens."),
      ("g2", "Hypokinesis: thickens less", "big", cav(108, 148), "Hypokinesis: mild 10 to 30 percent, severe under 10 percent."),
      ("g3", "Akinesis: no thickening", "big", cav(108, 168), "Akinesis: the segment does not thicken at all."),
      ("g4", "Dyskinesis: moves outward", "bad big", cav(108, 208), "Dyskinesis: paradoxical systolic bulging.")]
labels = "".join(f'<text id="{i}" class="{c}" x="440" y="810" text-anchor="middle">{t}</text>' for i, t, c, *_ in GR)
svg = SVG("60 60 760 800", f"""
  {short_axis()}
  <path id="arc" class="ln-accent" stroke-width="8" fill="none" stroke-linecap="round" d="M372 178 C440 148 560 148 628 178"/>
  <g id="l-seg"><circle class="dot" cx="500" cy="156" r="6"/><path class="lead" d="M500 156 L560 104"/><text class="s" x="570" y="102">anterior wall</text></g>
  <text class="s" x="206" y="462" text-anchor="middle">RV</text>
  {labels}
""")
beat = dict(dur=0.55, repeat=3, yoyo=True, ease="sine.inOut")
steps = [show("#arc", "n", dur=0.3), show("#l-seg", dur=0.3)]
prev = None
for (i, t, c, d, n), cue in zip(GR, ("n", "h", "a", "d")):
    if prev: steps.append(hide("#" + prev, cue, dur=0.2))
    steps += [to("#cav", None if prev else cue, attr={"d": d}, note=n, **beat), to("#pm1", x=36, y=-46, **beat), to("#pm2", x=-44, y=-39, **beat), show("#" + i, at=0.2)]
    prev = i

save(276, "Intraoperative echocardiography", "56.1", [
 Q("The question. Which is correct for the assessment of left ventricular regional wall motion by anaesthesia?",
   "Which is correct for assessment of **LV regional wall motion**?"),
 A("The correct answer is {reveal}D. {state}Dyskinesis is paradoxical systolic motion: the segment moves outward while the rest of the ventricle contracts.",
   ["Normal >40 percent thickening", "Mild hypokinesis = 25 to 40 percent thickening", "Severe hypokinesis = 20 percent thickening", "Dyskinesis = paradoxical systolic motion", "Akinetic <10 percent thickening"], 3,
   "**Dyskinesis** is **paradoxical systolic motion**."),
 DIV,
 D("Four grades of one segment",
   "{n}This is the left ventricle cut across, as the probe sees it. In systole a normal segment moves in, and thickens by more than 30 percent. {h}A hypokinetic segment thickens less. {a}An akinetic segment does not thicken at all. {d}A dyskinetic segment does the opposite: it bulges outward in systole.",
   svg, steps),
 TB("The grading on the screen",
    "{a}Normal: above 30 percent. {b}Mild hypokinesis: 10 to 30. {c}Severe hypokinesis: below 10. {d}Akinesis: none.",
    ["Grade", "Systolic thickening"],
    [ROW(["Normal", "Over 30 percent"], "a"), ROW(["Mild hypokinesis", "10 to 30 percent"], "b"), ROW(["Severe hypokinesis", "Under 10 percent"], "c"),
     ROW(["Akinesis", "None"], "d"), ROW(["Dyskinesis", "{-Outward motion-}"], None, True)]),
 R("Take home. {a}A new wall motion abnormality is an early sign of ischaemia, often before the E C G. {answer}Dyskinesis is paradoxical systolic motion.",
   [("a", "New wall motion abnormality: **early ischaemia**")],
   "D · **Dyskinesis = paradoxical systolic motion**"),
])
