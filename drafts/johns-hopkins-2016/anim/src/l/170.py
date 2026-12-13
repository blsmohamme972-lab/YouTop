from sb import *
from atlas import lab, DEFS
from parts import *

LVI = dict(LVN); LVI.update(wall="M250 300 C250 560 350 780 450 824 C610 800 726 580 668 300 Z", cav="M300 300 C300 520 380 720 450 762 C574 730 676 540 618 300 Z",
           la="M300 300 L300 170 C300 96 600 96 600 170 L618 300 Z", law="M262 300 L262 164 C262 54 638 54 638 164 L656 300 Z",
           ant="M300 300 L472 396", post="M618 300 L486 396", ca="M472 396 L372 600", cp="M486 396 L592 612", pa=(0, 0), pp=(64, 12))
DOT = lambda i, x: f'<g id="{i}"><circle cx="{x}" cy="300" r="15" fill="#C98A1B" stroke="#7A5210" stroke-width="4"/></g>'
svg = SVG("40 30 920 880", f"""
  {DEFS}<g transform="translate(180 0)">{lv_long(LVN)}
  <path id="inf" d="M640 320 C668 470 620 660 520 772 C580 660 620 480 610 320 Z" fill="#6C7186"/>
  {DOT("anl", 300)}{DOT("anr", 606)}
  <g id="dep"><path d="M700 300 L700 396 M686 300 L714 300 M686 396 L714 396" stroke="#25282D" stroke-width="5" fill="none"/></g>
  </g><path id="jet" d="M658 420 C656 330 650 240 648 130" fill="none" stroke="none"/>
  {lab("l-n", 60, 200, ["In systole the", "annulus moves", "and narrows"], cls="good")}
  {lab("l-i", 60, 200, ["Infarct: the wall", "pulls the papillary", "muscle outward"], cls="bad")}
  {lab("l-d", 60, 520, ["tented leaflets:", "coaptation depth", "increases"], cls="hl", lh=32)}
  {lab("l-a", 60, 760, ["Lateral annulus:", "it hardly moves"], cls="bad")}
""")
UP = dict(y=-22, dur=0.45, yoyo=True, ease="sine.inOut")
save(170, "Ischemic mitral regurgitation", "34.5", [
 Q("The question. Which is correct in ischemic mitral regurgitation?",
   "Which is correct in **ischemic mitral regurgitation**?"),
 A("The correct answer is {reveal}A. {state}There is decreased motion of the lateral annulus.",
   ["There is decreased motion of the lateral annulus", "Isolated papillary muscle dysfunction typically causes substantial MR", "Diastolic dysfunction of the inferior wall is the prerequisite lesion",
    "IMR results in decreased coaptation depth", "Valvular tenting is not present in IMR"], 0,
   "In IMR the **lateral annulus moves less**."),
 DIV,
 D("The wall pulls, the annulus stops",
   "{n}In a healthy heart, the mitral annulus moves and narrows with every systole, and the leaflets meet. {i}After an infarction, the damaged wall bulges and carries its papillary muscle outward. {t}The chords pull the leaflets down into a tent. They meet deeper, or not at all, and the valve leaks. {a}And the annulus beside the infarct, its lateral part, hardly moves.",
   svg,
   [to("#anl", "n", **UP, repeat=5, note="Normal: the annulus moves and narrows in systole."), to("#anr", **UP, repeat=5), show("#l-n", at=0.2),
    show("#inf", "i", opacity=0.5, dur=0.8, note="The infarcted wall displaces the papillary muscle.")] + lv_morph(to, LVI, 1.8, at=0.6) + [to("#inf", at=0.6, x=30, dur=1.8), to("#anr", at=0.6, x=12, dur=1.8), hide("#l-n", dur=0.2), show("#l-i", at=0.4),
    show("#dep", "t", note="Tethering: leaflet tenting and a greater coaptation depth."), show("#l-d", at=0.3), flow("#jet", at=0.8, until="a", count=6, dur=1.2, color="#C0392B", r=9),
    to("#anl", "a", **UP, repeat=7, note="Decreased motion of the lateral annulus, next to the infarct."), pulse("#anr", at=0.4, times=1, scale=1.0), show("#l-a", at=0.3), hide("#l-i", dur=0.2)],
   hidden=["#inf", "#dep", "#l-n", "#l-i", "#l-d", "#l-a"]),
 WN("Why not the others? {b}A papillary muscle that fails alone causes little regurgitation. {c}It is systolic, not diastolic, dysfunction of the wall. {d}Coaptation depth increases, and tenting is the rule.",
    [W("b", "B · isolated papillary dysfunction", "little regurgitation on its own"), W("c", "C · diastolic dysfunction", "**systolic** dysfunction"), W("d", "D, E · less depth, no tenting", "depth **increases**; tenting is typical")]),
 R("Take home. {a}Ischemic regurgitation is a disease of the ventricle, not of the leaflets. {answer}There is decreased motion of the lateral annulus.",
   [("a", "The wall pulls; the leaflets **tent**")],
   "A · **Decreased motion of the lateral annulus**"),
])
