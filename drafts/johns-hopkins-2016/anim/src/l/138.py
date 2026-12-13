from sb import *
from atlas import *
from parts import clock, badge
import math

GY, GH = 380, 400
tk = lambda i, a: f'<g id="{i}"><circle cx="{300 + 190 * math.sin(math.radians(a)):.0f}" cy="{640 - 190 * math.cos(math.radians(a)):.0f}" r="30" fill="#2F7D5B"/><text x="{300 + 190 * math.sin(math.radians(a)):.0f}" y="{650 - 190 * math.cos(math.radians(a)):.0f}" text-anchor="middle" style="fill:#FBF9F4;font-size:22px;font-weight:600">ACT</text></g>'
svg = SVG("0 60 1000 860", f"""
  {DEFS}{tube("M430 200 L960 200", 44, "ven", "vein")}
  <g id="syr"><path d="M390 200 L440 200" stroke="#767D86" stroke-width="5"/><rect x="150" y="166" width="240" height="68" rx="10" fill="#FBF9F4" stroke="#767D86" stroke-width="4"/><rect id="drug" x="156" y="172" width="228" height="56" rx="6" fill="#C9A0C4"/>
    <g id="plg"><rect x="60" y="184" width="100" height="32" fill="#CBD0D5" stroke="#767D86" stroke-width="4"/><rect x="40" y="160" width="20" height="80" rx="6" fill="#A2A9B1" stroke="#767D86" stroke-width="4"/><rect x="146" y="170" width="18" height="60" rx="4" fill="#4E545B"/></g></g>
  <path id="fh" d="M440 200 L960 200" fill="none" stroke="none"/>
  <text x="150" y="130">heparin, 300 units per kg</text>
  {clock(300, 640, 130, "", 359, "ck")}{tk("t1", 120)}{tk("t2", 240)}{tk("t3", 0)}
  {gauge("ga", 720, GY, 110, GH, "#8E5C80", "ACT", 0.12)}
  {lab("l-f", 560, 330, ["full dose"], cls="hl")}
  {lab("l-20", 220, 880, ["every 20 minutes"], cls="hl")}
""")
H = dict(svgOrigin="300 640", ease="power1.inOut")
save(138, "Off-pump coronary bypass", "28.3", [
 Q("The question. Which of the following is true regarding anticoagulation for off-pump coronary bypass?",
   "Which is true regarding **anticoagulation** for OPCAB?"),
 A("The correct answer is {reveal}D: A and C. {state}Full dose heparin is used, and the activated clotting time is repeated every 20 minutes.",
   ["Full-dose heparin (300 units/kg) should be used", "ACT should be maintained around 250 s", "Repeat ACT should be performed every 20 min", "A and C", "All of the above"], 3,
   "**Full-dose heparin**, and an **ACT every 20 minutes**."),
 DIV,
 D("No pump, still full heparin",
   "{h}By this book, the off-pump patient receives the full dose of heparin: 300 units per kilogram, as for bypass. {t}Then the activated clotting time is checked again, and again, {u}every 20 minutes, {v}and kept well above 250 seconds. {w}The reason: each coronary artery is opened and occluded in turn, and blood stands still there. It must not clot.",
   svg,
   [to("#plg", "h", x=210, dur=1.6, note="Full-dose heparin: 300 units per kilogram."), to("#drug", attr={"x": 366, "width": 18}, dur=1.6), flow("#fh", at=0.3, until="t", count=6, dur=1.4, color="#C9A0C4", r=9), to("#gaf", at=0.8, attr=gset(GY, GH, 0.88), dur=1.4), show("#l-f", at=0.6),
    to("#ckh", "t", rotation=120, **H, dur=1.0, note="The activated clotting time is repeated every 20 minutes."), show("#t1", at=0.9, pop=True), to("#gaf", attr=gset(GY, GH, 0.74), dur=1.0), to("#gaf", at=1.1, attr=gset(GY, GH, 0.88), dur=0.5),
    to("#ckh", "u", rotation=240, **H, dur=1.0), show("#t2", at=0.9, pop=True), show("#l-20", at=0.3), to("#gaf", attr=gset(GY, GH, 0.74), dur=1.0), to("#gaf", at=1.1, attr=gset(GY, GH, 0.88), dur=0.5),
    to("#ckh", "v", rotation=360, **H, dur=1.0, note="The book keeps the ACT well above 250 seconds, not around it."), show("#t3", at=0.9, pop=True),
    pulse("#vein", "w", times=2, scale=1.03, note="Opened, occluded coronary arteries and stagnant blood: clotting must be prevented.")],
   hidden=["#t1", "#t2", "#t3", "#cka", "#l-f", "#l-20"]),
 P("Reading the options",
   "{a}A is true: full dose heparin. {c}C is true: an activated clotting time every 20 minutes. {b}B is false: the target is well above 250 seconds. So the answer is A and C.",
   [I("a", "A: **full-dose heparin**", icon="check"), I("c", "C: **ACT every 20 min**", icon="check"), I("b", "B: around 250 s is **too low**", icon="cross")]),
 R("Take home. {a}Off pump does not mean off heparin. {answer}Full dose heparin, and an activated clotting time every 20 minutes: A and C.",
   [("a", "Off pump is **not** off heparin")],
   "D · **A and C**"),
])
