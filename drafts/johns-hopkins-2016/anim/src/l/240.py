from sb import *

# The base of the heart seen from above, atria removed: pulmonary valve in front (top), aortic in the
# middle, mitral behind on the left, tricuspid behind on the right.
def cusps3(cx, cy, r):
    import math
    out = ""
    for a in (90, 210, 330):
        x = cx + r * math.cos(math.radians(a)); y = cy - r * math.sin(math.radians(a))
        out += f'<path class="thin" d="M{cx} {cy} L{x:.0f} {y:.0f}"/>'
    return out

svg = SVG("0 0 900 860", f"""
  <text class="mono" x="450" y="44" text-anchor="middle">BASE OF THE HEART · FROM ABOVE</text>
  <path id="lawall" class="ln-neutral" stroke-width="30" stroke-linecap="round" d="M250 400 C80 420 60 640 190 730 C260 778 380 770 440 700"/>
  <path id="rawall" class="ln-neutral" stroke-width="30" stroke-linecap="round" d="M650 400 C820 420 850 640 720 730 C650 778 530 770 470 700"/>
  <circle class="neutral" cx="420" cy="170" r="78"/>{cusps3(420, 170, 78)}
  <g id="skel">
    <ellipse class="sysA" cx="300" cy="560" rx="150" ry="118"/>
    <ellipse class="sysA" cx="610" cy="560" rx="140" ry="122"/>
    <circle class="sysA" cx="455" cy="350" r="92"/>
    <path class="sysA" d="M388 412 L360 470 L440 500 L470 440 Z"/>
    <path class="sysA" d="M520 414 L470 440 L480 505 L560 468 Z"/>
  </g>
  <ellipse class="cavity" cx="300" cy="560" rx="122" ry="90"/><path class="thin" d="M190 560 C250 610 350 610 410 560"/>
  <ellipse class="cavity" cx="610" cy="560" rx="112" ry="94"/><path class="thin" d="M610 590 L610 652 M610 590 L512 548 M610 590 L708 548"/>
  <circle id="avc" class="cavity" cx="455" cy="350" r="64"/><g id="avcusps">{cusps3(455, 350, 64)}</g>
  <text class="s" x="326" y="150" text-anchor="end">Pulmonary</text>
  <text class="s" x="300" y="530" text-anchor="middle">Mitral</text>
  <text class="s" x="610" y="530" text-anchor="middle">Tricuspid</text>
  <text class="s" x="566" y="330">Aortic</text>
  <g id="l-skel"><circle class="dot" cx="455" cy="455" r="6"/><path class="lead" d="M455 455 L700 300"/><text class="hl" x="708" y="290">Fibrous skeleton</text></g>

  <path id="t1" class="ln-accent" stroke-width="34" stroke-linecap="round" d="M96 520 C80 600 120 690 190 730"/>
  <path id="p1" class="ln-sysB" stroke-width="30" stroke-linecap="round" d="M96 520 C80 600 120 690 190 730"/>
  <g id="l-1"><text class="good" x="40" y="820">Atrial wall: excise and patch</text></g>

  <circle id="t2" class="accent" cx="455" cy="350" r="50"/>
  <g id="p2"><circle class="metal" cx="455" cy="350" r="66"/><circle class="cavity" cx="455" cy="350" r="48"/><path class="line" d="M455 302 L455 398"/></g>
  <g id="l-2"><text class="good" x="860" y="820" text-anchor="end">Aortic valve: replace</text></g>

  <path id="t3" class="ln-accent" stroke-width="36" stroke-linecap="round" d="M168 620 C210 690 330 700 410 640"/>
  <g id="x3"><path class="bad" fill="none" stroke-width="12" stroke-linecap="round" d="M250 610 L350 710 M350 610 L250 710"/></g>
  <g id="l-3"><text class="bad big" x="450" y="822" text-anchor="middle">Mitral annulus: unresectable</text></g>
""")

save(240, "Cardiac sarcoma", "48.5", [
 Q("The question. Which characteristic would make a primary sarcoma of the heart unresectable?",
   "Which characteristic would render a **primary sarcoma of the heart** **unresectable**?"),
 A("The correct answer is {reveal}A: involvement of the mitral valve annulus. {state}The annulus is part of the heart's fibrous skeleton, and it cannot be cut out and rebuilt.",
   ["Involvement of the mitral valve annulus", "Involvement of two-thirds of the left atrial wall", "Involvement of two-thirds of the right atrial wall",
    "Involvement of the right ventricular free wall", "Involvement of the aortic valve"], 0,
   "Tumour in the **mitral annulus**, part of the fibrous skeleton, cannot be resected."),
 DIV,
 D("What can be rebuilt",
   "{sk}The valve rings are joined in one fibrous skeleton, the frame of the heart. {w}Tumour in an atrial wall, even two-thirds of it, is cut out and the wall is patched. {av}An involved aortic valve is replaced. {mv}But tumour in the mitral annulus sits in the frame itself. It cannot be removed with a clear margin.",
   svg,
   [pulse("#skel", "sk", times=1, scale=1.04, note="The fibrous skeleton holds the valves and the chambers together."), show("#l-skel"),
    hide("#l-skel", "w", dur=0.3), show("#t1", note="Atrial wall: resect, then rebuild with a patch."),
    hide("#t1", at=1.6, dur=0.4), drw("#p1", at=1.8, dur=0.9), show("#l-1", at=2.0),
    show("#t2", "av", pop=True, note="Aortic valve: excise and replace it."), hide("#t2", at=1.2, dur=0.4), hide("#avcusps", at=1.2, dur=0.3), show("#p2", at=1.4), show("#l-2", at=1.5),
    hide("#l-1", "mv", dur=0.3), hide("#l-2", dur=0.3), show("#t3", note="Mitral annulus: no clear margin without breaking the frame."),
    pulse("#t3", at=0.6, times=2, scale=1.05), show("#x3", at=2.2, pop=True), show("#l-3", at=2.4)],
   hidden=["#p2"]),
 TB("Resectable or not",
    "{a}Left or right atrial wall: patch. {b}Right ventricular free wall: reconstruct. {c}Aortic valve: replace. {d}Mitral annulus: unresectable.",
    ["Tumour in", "Surgeon's answer"],
    [ROW(["Atrial wall (even two-thirds)", "Excise, patch with pericardium"], "a"), ROW(["RV free wall", "Excise and reconstruct"], "b"),
     ROW(["Aortic valve", "Replace the valve"], "c"), ROW(["Mitral annulus", "{-Unresectable-}"], "d", True)]),
 R("Take home. {a}Walls and valves can be rebuilt; the skeleton cannot. {answer}Mitral annulus involvement makes a cardiac sarcoma unresectable.",
   [("a", "Walls and valves can be rebuilt; the **fibrous skeleton** cannot")],
   "A · Involvement of the **mitral valve annulus**"),
])
