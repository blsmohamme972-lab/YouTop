from sb import *
from atlas import lab, DEFS
from parts import *

def lf(cue, ant, post, ca, cp, dur=0.8, **kw):
    e = dict(dur=dur, ease="power2.inOut")
    return [to("#ant", cue, attr={"d": ant}, **e, **kw), to("#post", attr={"d": post}, **e), to("#ca", attr={"d": ca}, **e), to("#cp", attr={"d": cp}, **e)]
N = (LVN["ant"], LVN["post"], LVN["ca"], LVN["cp"])
T1 = ("M300 300 L420 326", "M600 300 L480 326", "M420 326 L372 600", "M480 326 L528 600")
T2 = ("M300 300 L454 332", "M600 300 L470 252", "M454 332 L372 600", "M470 252 L500 400")
T3 = ("M300 300 L404 384", "M600 300 L512 372", "M404 384 L372 600", "M512 372 L528 600")
big = lambda i, t: f'<text id="{i}" x="60" y="200" style="font-size:64px;font-weight:700;fill:#25282D">{t}</text>'
svg = SVG("40 30 920 880", f"""
  {DEFS}<g transform="translate(180 0)">{lv_long(LVN)}<path id="scar" d="M604 420 C640 520 600 680 520 770 C560 690 590 560 604 420 Z" fill="#6C7186"/>
  </g><path id="jet" d="M630 420 C632 330 628 240 630 130" fill="none" stroke="none"/>
  {big("t1", "I")}{big("t2", "II")}{big("t3", "IIIa")}{big("t4", "IIIb")}
  {lab("l-1", 60, 260, ["normal motion:", "a wide annulus"], cls="s", lh=30)}
  {lab("l-2", 60, 260, ["excess motion:", "prolapse, flail"], cls="s", lh=30)}
  {lab("l-3", 60, 260, ["restricted, systole", "and diastole:", "rheumatic"], cls="s", lh=30)}
  {lab("l-4", 60, 260, ["restricted in", "systole only:", "ischaemic"], cls="bad", lh=32)}
""")
pre = []
save(167, "Mitral valve disease", "34.2", [
 Q("The question. Which is accurate according to the Carpentier classification of the mitral valve?",
   "Which is accurate in the **Carpentier classification**?"),
 A("The correct answer is {reveal}E. {state}Type three b is ischemic mitral insufficiency.",
   ["Type IIIb = excessive motion during systole", "Type I = isolated leaflet prolapse", "Type II = annular dilation", "Type IIIa = excessive motion during diastole", "Type IIIb = ischemic mitral insufficiency"], 4,
   "**Type IIIb**: restricted in systole: **ischemic** mitral regurgitation."),
 DIV,
 D("How do the leaflets move?",
   "{a}Type one: the leaflets move normally, but the annulus is wide, or a leaflet has a hole. {b}Type two: a leaflet moves too far. It prolapses, or flails. {c}Type three a: the leaflets are stiff, restricted both in systole and in diastole, as in rheumatic disease. {d}Type three b: after an infarction, the wall of the ventricle moves outward and pulls the chords down. The leaflets are restricted in systole, and cannot close. That is ischemic regurgitation.",
   svg,
   lf("a", *T1, note="Type I: normal leaflet motion; annular dilatation or perforation.") + [show("#t1", pop=True), show("#l-1", at=0.2)]
   + lf("b", *T2, note="Type II: excessive motion; prolapse or flail.") + [hide("#t1, #l-1", dur=0.2), show("#t2", at=0.2, pop=True), show("#l-2", at=0.3)]
   + lf("c", *T3, note="Type IIIa: restricted in systole and diastole; rheumatic.") + [hide("#t2, #l-2", dur=0.2), show("#t3", at=0.2, pop=True), show("#l-3", at=0.3), to("#ant, #post", at=0.3, strokeWidth=16, dur=0.6)]
   + [hide("#t3, #l-3", "d", dur=0.2), to("#ant, #post", strokeWidth=9, dur=0.4)]  + lv_morph(to, LVD, 1.8, at=0.8, note="Type IIIb: restricted in systole; the tethered leaflets of ischaemic regurgitation.")
   + [show("#t4", at=0.4, pop=True), show("#l-4", at=0.6), flow("#jet", at=3.0, count=6, dur=1.2, color="#C0392B", r=9)],
   hidden=["#scar", "#t1", "#t2", "#t3", "#t4", "#l-1", "#l-2", "#l-3", "#l-4"]),
 TB("The four types",
    "{a}One: normal motion. {b}Two: excess motion. {c}Three a: restricted, systole and diastole. {d}Three b: restricted in systole.",
    ["Type", "Leaflet motion", "Example"],
    [ROW(["I", "Normal", "Annular dilatation"], "a"), ROW(["II", "Excessive", "Prolapse, flail"], "b"), ROW(["IIIa", "Restricted, both phases", "Rheumatic"], "c"), ROW(["IIIb", "Restricted in systole", "Ischaemic"], "d", True)]),
 R("Take home. {a}The classification is about leaflet motion, not about cause. {answer}Type three b is ischemic mitral insufficiency.",
   [("a", "Normal · excessive · restricted")],
   "E · **Type IIIb = ischemic MR**"),
])
