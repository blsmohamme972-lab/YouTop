from sb import *

def bar(i, y, cls): return f'<rect id="{i}" class="{cls}" x="330" y="{y}" width="0" height="30" rx="4"/>'
svg = SVG("0 0 900 940", f"""
  <ellipse class="muscle" cx="450" cy="470" rx="190" ry="105"/>
  <path class="artery" style="stroke-width:10" d="M330 430 C400 450 480 470 590 520"/>
  <circle id="tgt" class="dot" cx="450" cy="462" r="9"/>
  <path class="ln-neutral" stroke-width="46" fill="none" d="M70 290 C240 90 660 90 830 290"/>
  <rect class="panel" x="238" y="130" width="34" height="76" rx="6" transform="rotate(-24 255 168)"/><rect class="panel" x="433" y="98" width="34" height="76" rx="6"/><rect class="panel" x="628" y="130" width="34" height="76" rx="6" transform="rotate(24 645 168)"/>
  <line id="a1" class="ln-neutral" style="stroke:#5C6068" stroke-width="8" stroke-linecap="round" x1="222" y1="92" x2="425" y2="448"/>
  <line id="a2" class="ln-neutral" style="stroke:#5C6068" stroke-width="12" stroke-linecap="round" x1="450" y1="50" x2="450" y2="330"/>
  <line id="a3" class="ln-neutral" style="stroke:#5C6068" stroke-width="8" stroke-linecap="round" x1="678" y1="92" x2="475" y2="448"/>
  <g id="l-p"><text class="s" x="450" y="36" text-anchor="middle">camera</text><text class="s" x="140" y="76" text-anchor="middle">robot arm</text><text class="s" x="760" y="76" text-anchor="middle">robot arm</text></g>
  <text class="mono" x="80" y="655">TIME ON THE CLOCK</text>
  <rect class="neutral" x="560" y="634" width="26" height="26" rx="4"/><text class="s" x="596" y="656">open</text><rect class="accent" x="690" y="634" width="26" height="26" rx="4"/><text class="s" x="726" y="656">TECAB</text>
  <text x="80" y="738">Cross-clamp</text>{bar("c0", 690, "neutral")}{bar("c1", 728, "accent")}
  <text x="80" y="858">Bypass</text>{bar("b0", 810, "neutral")}{bar("b1", 848, "accent")}
""")
def jig(i, dx, at): return to(i, at=at, attr={"x2": dx}, dur=0.5, repeat=5, yoyo=True, ease="sine.inOut")

save(269, "Minimally invasive coronary surgery", "54.4", [
 Q("The question. Totally endoscopic coronary artery bypass surgery is associated with which of the following?",
   "**TECAB** surgery is associated with:"),
 A("The correct answer is {reveal}B. {state}TECAB is associated with prolonged cross-clamp and cardiopulmonary bypass times.",
   ["Requirement for CPB and arrested heart", "Prolonged cross-clamp and CPB times", "Conversion to open incisions in about 20 percent of patients",
    "Reduced midterm freedom from angina compared with standard CAB", "Ideally suited for intramyocardial LAD"], 1,
   "TECAB brings **prolonged cross-clamp and CPB times**."),
 DIV,
 D("Sewing through keyholes",
   "{p}In TECAB the chest stays closed. A camera and two robot arms pass through ports in the chest wall. {s}Every stitch of the anastomosis is placed from a distance, {t}so on the arrested heart the cross-clamp and bypass times run longer than in open surgery.",
   svg,
   [drw("#a2", "p", dur=0.6, note="Ports only: a camera and two robotic arms."), drw("#a1", at=0.4, dur=0.7), drw("#a3", at=0.6, dur=0.7), show("#l-p", at=0.8),
    pulse("#tgt", "s", times=3, scale=1.8, note="The anastomosis is sewn remotely: slower than by hand."), jig("#a1", 438, 0.1), jig("#a3", 462, 0.3),
    to("#c0", "t", attr={"width": 210}, dur=0.8, note="Longer cross-clamp and bypass times."), to("#c1", at=0.3, attr={"width": 400}, dur=1.4),
    to("#b0", at=0.9, attr={"width": 280}, dur=0.8), to("#b1", at=1.2, attr={"width": 480}, dur=1.4)]),
 WN("{a}It can be done on the beating heart, so bypass is not always needed. {c}Conversion is well under 20 percent. {d}Freedom from angina matches standard surgery. {e}An intramyocardial L A D is hard to find through a scope.",
    [W("a", 0, "Also done on the **beating heart**"), W("c", 2, "Conversion is **well under 20 percent**"), W("d", 3, "Freedom from angina is **comparable**"), W("e", 4, "Intramyocardial LAD: a **relative contraindication**")]),
 R("Take home. {a}A closed chest costs time. {answer}Cross-clamp and bypass times are prolonged.",
   [("a", "Closed chest, robot, **longer times**")],
   "B · **Prolonged cross-clamp and CPB times**"),
])
