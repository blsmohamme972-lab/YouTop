from sb import *
from atlas import *
from parts import clamp, cannula, cool, flows, badge

BEAT = dict(scale=1.04, svgOrigin="540 680", dur=0.32, yoyo=True, ease="sine.inOut")
clock = ('<g id="clock"><circle cx="-10" cy="640" r="96" fill="#FBF9F4" stroke="#4E545B" stroke-width="7"/>'
         + "".join(f'<path d="M{-10 + 80 * __import__("math").sin(a * 0.5236):.0f} {640 - 80 * __import__("math").cos(a * 0.5236):.0f} L{-10 + 92 * __import__("math").sin(a * 0.5236):.0f} {640 - 92 * __import__("math").cos(a * 0.5236):.0f}" stroke="#4E545B" stroke-width="5"/>' for a in range(12))
         + '<path id="arc" d="M-10 566 A74 74 0 0 1 54.1 677" fill="none" stroke="#E8472A" stroke-width="14" stroke-linecap="round"/>'
         + '<g id="hand"><path d="M-10 640 L-10 570" stroke="#25282D" stroke-width="8" stroke-linecap="round"/></g><circle cx="-10" cy="640" r="10" fill="#25282D"/>'
         + '<text class="s" x="-10" y="772" text-anchor="middle">hours of arrest</text></g>')
svg = SVG("-130 30 1090 900", ext() + cool() + clamp() + cannula(kind="art") + flows() + f"""
  {clock}
  {badge("b1", -112, 300, "oxygen")}{badge("b2", -112, 358, "buffers")}{badge("b3", -112, 416, "antioxidants")}
  {lab("l-g", -112, 110, ["blood", "cardioplegia"], (120, 238), "hl", frm=(-30, 150))}
  {lab("l-t", -80, 836, "4 hours", cls="bad big")}
  {lab("l-r", 780, 150, ["complete", "recovery"], cls="good big", lh=44)}
""")

save(122, "Blood cardioplegia", "25.2", [
 Q("The question. Which of the following is correct regarding blood cardioplegia?",
   "Which is correct regarding **blood cardioplegia**?"),
 A("The correct answer is {reveal}B. {state}Blood cardioplegia allows complete recovery of function after 4 hours of arrest.",
   ["Only method available for cardiac arrest", "Allows complete recovery of function after 4 h of arrest", "Can only be used if anticipated arrest time is under 2 h",
    "Shifts the oxyhemoglobin dissociation curve to the left", "Must ideally be given cold"], 1,
   "It allows **complete recovery** after **4 hours** of arrest."),
 DIV,
 D("Four hours, and back",
   "{g}Blood cardioplegia arrests the heart, and keeps feeding it. With the potassium come oxygen, the buffers of blood, and its natural antioxidants. {t}So the arrest can be long: even after 4 hours of it, {r}when the clamp comes off, the heart can recover its function completely.",
   svg,
   [show("#clamp", "g", pop=True, dur=0.4), drw("#cann path", dur=0.8, note="Blood cardioplegia: potassium arrest, carried in oxygenated blood."), show("#l-g", at=0.3), flow("#fr", at=0.6, until="r", count=5, dur=2.4, color="#E8472A", r=7), flow("#fl", at=0.6, until="r", count=6, dur=2.6, color="#E8472A", r=7),
    show("#cool", at=1.0, opacity=0.3, dur=1.2), show("#b1, #b2, #b3", at=1.6, pop=True, stagger=0.7),
    to("#hand", "t", rotation=120, svgOrigin="-10 640", dur=3.0, ease="none", note="The arrested heart is still supplied: long arrests are tolerated."), drw("#arc", dur=3.0), show("#l-t", at=2.4),
    hide("#clamp", "r", dur=0.5, note="Complete recovery of function, even after 4 hours of arrest."), hide("#cann", dur=0.5), hide("#l-g", dur=0.3), hide("#cool", dur=1.0), to("#vent", at=0.8, **BEAT, repeat=13), show("#l-r", at=0.9)],
   hidden=["#cool", "#clamp", "#b1", "#b2", "#b3", "#l-g", "#l-t", "#l-r"]),
 WN("{a}It is not the only method of arrest: crystalloid solutions exist. {c}It is not limited to arrests under 2 hours. {d}It does not shift the oxyhemoglobin curve to the left. {e}And it can be given warm as well as cold.",
    [W("a", 0, "**Crystalloid** cardioplegia exists too"), W("c", 2, "Long arrests are **tolerated**"), W("d", 3, "No leftward shift"), W("e", 4, "**Warm or cold**")]),
 R("Take home. {a}Blood brings oxygen, buffers and antioxidants to the arrested heart. {answer}It allows complete recovery of function after 4 hours of arrest.",
   [("a", "Oxygen, **buffers**, antioxidants")],
   "B · **Complete recovery after 4 h** of arrest"),
])
