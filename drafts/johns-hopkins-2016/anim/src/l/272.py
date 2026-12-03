from sb import *
from atlas import *

SP = dict(lm="M320 520 L420 566", lad="M420 566 C470 548 520 540 566 552", lcx="M420 566 C426 650 470 730 566 770")
CR = dict(lm="M296 478 L350 500", lad="M350 500 C430 560 520 690 596 806", lcx="M350 500 C338 540 342 572 360 594")
svg = SVG("0 0 900 940", f"""
  {DEFS}{cel(ring(150, 250, 38), "neutral")}{cel("M224 220 L760 220 C794 220 794 284 760 284 L224 284 C190 284 190 220 224 220 Z", "neutral")}
  <circle class="accent" cx="380" cy="252" r="12"/>
  <text class="mono" x="150" y="330" text-anchor="middle">HEAD</text><text class="mono" x="740" y="330" text-anchor="middle">FEET</text>
  <line id="beam" class="thin" x1="380" y1="252" x2="380" y2="100"/>
  <g id="det"><rect class="sysC" x="330" y="74" width="100" height="28" rx="6"/></g>
  <text id="l-cau" class="s" x="560" y="52" text-anchor="middle">tilted to the feet: caudal</text>
  <text id="l-cra" class="good" x="250" y="52" text-anchor="middle">tilted to the head: cranial</text>
  <circle class="panel" cx="450" cy="640" r="262"/>
  {tube(SP['lcx'], 15, "art", "lcx", cap="round")}{tube(SP['lad'], 15, "art", "lad", cap="round")}{tube(SP['lm'], 22, "art", "lm", cap="round")}
  <g id="sp"><text class="s" x="330" y="494">LM</text><text class="s" x="580" y="792">LCx</text><text x="584" y="540">LAD</text></g>
  <text id="l-short" class="bad" x="560" y="492" text-anchor="middle">foreshortened</text>
  <g id="br"><path class="artery" style="stroke-width:6" d="M432 566 L500 540 M492 650 L566 640 M548 736 L610 740 M410 546 L400 610 M468 618 L444 676 M524 700 L494 752"/></g>
  <g id="cr"><text class="s" x="270" y="462">LM</text><text class="s" x="300" y="620">LCx</text><text class="good" x="630" y="800">LAD</text></g>
  <text id="l-long" class="good" x="640" y="600" text-anchor="middle">laid out</text><text id="l-long2" class="good" x="640" y="640" text-anchor="middle">full length</text>
""")
def view(v, cue, **kw):
    k = dict(dur=1.5, ease="power2.inOut")
    return [to("#lm path", cue, attr={"d": v["lm"]}, **k, **kw), to("#lad path", attr={"d": v["lad"]}, **k), to("#lcx path", attr={"d": v["lcx"]}, **k)]

save(272, "Coronary angiography", "55.2", [
 Q("The question. Which of the following statements about angiographic views is false?",
   "Which statement about **coronary angiographic projections** is **false**?"),
 A("The false statement is {reveal}D. {state}The mid to distal L A D is not seen best in the L A O caudal projection; it is seen best in cranial views.",
   ["The ostium of the LM is best seen in the LAO or LAO cranial projection", "The distal LM is best seen in an AP or shallow RAO caudal view", "The LCx is best visualized in the RAO or LAO caudal projection",
    "The mid-to-distal LAD is best visualized in the LAO caudal projection", "The ostium of the RPDA is best seen using a shallow RAO view"], 3,
   "The **mid-to-distal LAD** is best seen in **cranial** views, not LAO caudal."),
 DIV,
 D("Where the camera stands",
   "{s}For the L A O caudal view, the detector is tilted toward the feet. It is the spider view: it opens the left main and its split. {f}But from there the L A D runs toward the camera, so it looks short. {c}Tilt the detector toward the head. Now the L A D is laid out along its whole length, with its septal and diagonal branches.",
   svg,
   [to("#det", "s", x=150, dur=1.0, ease="power2.inOut", note="LAO caudal, the spider view: left main bifurcation."), to("#beam", attr={"x2": 530}, dur=1.0, ease="power2.inOut"), show("#l-cau", at=0.6), show("#sp", at=0.2),
    pulse("#lad", "f", times=2, scale=1.0, note="The LAD is foreshortened in caudal views."), to("#lad .body", stroke="#E8472A", dur=0.4), show("#l-short", at=0.3),
    to("#det", "c", x=-130, dur=1.2, ease="power2.inOut", note="RAO cranial or AP cranial: the mid and distal LAD."), to("#beam", attr={"x2": 250}, dur=1.2, ease="power2.inOut"),
    hide("#l-cau", dur=0.3), hide("#sp", dur=0.3), hide("#l-short", dur=0.3), show("#l-cra", at=0.8)]
   + view(CR, None, at=0.6) + [to("#lad .body", at=0.6, stroke="#D9584A", dur=0.6), show("#cr", at=2.0), show("#br", at=2.1), show("#l-long", at=2.4), show("#l-long2", at=2.4)]),
 TB("The true statements",
    "{a}Left main ostium: L A O, or L A O cranial. {b}Distal left main: A P, or shallow R A O caudal. {c}Circumflex: caudal views. {d}The ostium of the posterior descending artery: a shallow R A O.",
    ["Segment", "Best view"],
    [ROW(["Left main ostium", "LAO or LAO cranial"], "a"), ROW(["Distal left main", "AP or shallow RAO caudal"], "b"), ROW(["Circumflex", "RAO or LAO caudal"], "c"),
     ROW(["Right PDA ostium", "Shallow RAO"], "d"), ROW(["Mid-to-distal LAD", "{+RAO or AP cranial+}"], None, True)]),
 R("Take home. {a}Caudal for the left main and circumflex, cranial for the L A D. {answer}The mid to distal L A D belongs to cranial views.",
   [("a", "**Caudal**: left main, circumflex. **Cranial**: LAD")],
   "D · LAD in LAO caudal: **false**"),
])
