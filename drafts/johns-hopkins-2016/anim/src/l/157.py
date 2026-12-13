from sb import *
from atlas import *
import math

GY, GH = 250, 300
fib = "".join(f'<path class="fb" d="M{500 + 205 * math.cos(math.radians(a)):.0f} {450 + 205 * math.sin(math.radians(a)):.0f} l{14 * math.cos(math.radians(a + 70)):.0f} {14 * math.sin(math.radians(a + 70)):.0f}" stroke="#6C7186" stroke-width="7" stroke-linecap="round"/>' for a in range(-60, 300, 30))
svg = SVG("-180 60 1000 830", short_axis() + f"""
  <g id="fib">{fib}</g>
  {gauge("gp", -150, GY, 100, GH, "#B4452F", "pressure load", 0.25)}
  {lab("l-n", -160, 130, ["Left ventricle,", "cut across"], cls="")}
  {lab("l-h", -160, 130, ["Concentric hypertrophy:", "thick, stiff walls"], cls="bad")}
  {lab("l-f", 560, 800, ["fibrosis"], (640, 600), "bad", frm=(600, 780))}
  {lab("l-v", -160, 130, ["New valve:", "the load is gone"], cls="good")}
  {lab("l-s", -160, 700, ["regression is slow,", "and may be", "incomplete"], cls="hl")}
""")
PM = lambda r: (dict(x=(r - 168) * math.cos(math.radians(232)), y=-(r - 168) * math.sin(math.radians(232))), dict(x=(r - 168) * math.cos(math.radians(318)), y=-(r - 168) * math.sin(math.radians(318))))
def cav(r, cue=None, dur=2.0, **kw):
    a, b = PM(r)
    return [to("#cav", cue, attr={"d": ring(*SAX, r)}, dur=dur, ease="power1.inOut", **kw), to("#pm1", dur=dur, ease="power1.inOut", **a), to("#pm2", dur=dur, ease="power1.inOut", **b)]

save(157, "Aortic valve disease", "32.2", [
 Q("The question. Which of the following is true regarding aortic valve stenosis?",
   "Which is true regarding **aortic valve stenosis**?"),
 A("The correct answer is {reveal}C. {state}Severe concentric and septal hypertrophy may not be correctable with valve replacement.",
   ["LV response: eccentric hypertrophy and increased compliance", "Coronary flow is impaired during late systole", "Severe concentric and septal hypertrophy may not be correctable with valve replacement",
    "Valve replacement normalizes function within 1 month", "Bicuspid valve occurs in 15 percent of the population"], 2,
   "Severe **concentric hypertrophy** may **not regress** after valve replacement."),
 DIV,
 D("Walls that grow inwards",
   "{n}This is the left ventricle, cut across. {p}A stenotic valve is a fixed obstruction, and the pressure inside the ventricle climbs. {h}The wall answers by thickening inwards: concentric hypertrophy. {f}With time, fibrosis is laid down, and the wall grows stiff. {v}A new valve removes the load. {s}But the muscle regresses slowly, over months to years, and when the hypertrophy was severe, some of it stays for good.",
   svg,
   [show("#l-n", "n", note="The left ventricle in short axis."),
    to("#gpf", "p", attr=gset(GY, GH, 0.9), dur=1.6, note="Aortic stenosis: a fixed obstruction, a pressure load.")]
   + cav(96, "h", 2.4, note="Concentric hypertrophy: the wall thickens inwards and compliance falls.") + [hide("#l-n", dur=0.2), show("#l-h", at=0.4),
    show("#fib .fb", "f", stagger=0.12, note="Progressive myocardial fibrosis."), show("#l-f", at=0.4),
    to("#gpf", "v", attr=gset(GY, GH, 0.25), dur=1.2, note="Valve replacement relieves the pressure load."), hide("#l-h", dur=0.2), show("#l-v", at=0.3)]
   + cav(128, "s", 3.4, note="Regression takes months to years; severe hypertrophy may not be corrected.") + [show("#l-s", at=0.6)],
   hidden=["#fib .fb", "#l-n", "#l-h", "#l-f", "#l-v", "#l-s"]),
 WN("Why not the others? {a}The hypertrophy is concentric, and compliance falls. {d}Recovery is neither complete nor rapid. {e}A bicuspid valve is found in 1 to 2 percent of people.",
    [W("a", "A · eccentric, more compliant", "**concentric**, and stiffer"), W("d", "D · normal within a month", "slow, sometimes incomplete"), W("e", "E · bicuspid in 15%", "about **1 to 2%**")]),
 R("Take home. {a}Pressure thickens the wall inwards, and fibrosis fixes it. {answer}Severe concentric and septal hypertrophy may not be corrected by valve replacement.",
   [("a", "Pressure load: **concentric** hypertrophy")],
   "C · **May not regress after valve replacement**"),
])
