from sb import *
from atlas import *
from parts import badge

tr, T = inset(ext("truncus"), (100, 30, 820, 900), (330, 600), 0.36, frame=False)
PT = "".join(f'<ellipse cx="{x}" cy="{y}" rx="20" ry="14" fill="#E8B23A" stroke="#7A5A10" stroke-width="3"/>' for x, y in ((380, 160), (380, 250), (620, 160), (620, 250)))
svg = SVG("-190 60 1120 900", tr + f"""
  {tube("M500 60 L500 330", 60, "neu", cap="round")}
  {vol("M500 150 C440 120 360 120 350 200 C340 280 400 320 470 300 L500 260 L530 300 C600 320 660 280 650 200 C640 120 560 120 500 150 Z", "mus", "thy", lx=.3, ly=.25)}
  <g id="pt">{PT}</g>
  <path id="thym" d="M420 380 C380 420 380 520 430 580 C460 600 540 600 570 580 C620 520 620 420 580 380 C550 360 450 360 420 380 Z" fill="none" stroke="#A8935F" stroke-width="6" stroke-dasharray="14 10"/>
  <text id="t-th" x="500" y="490" text-anchor="middle" class="mono">THYMUS?</text>
  {gauge("ca", 790, 300, 90, 300, "#2D6CB0", "calcium", 0.8)}
  {badge("b-i", -170, 820, "irradiated blood", "#2D6CB0")}
  {lab("l-t", -170, 130, ["Truncus: a 22q11", "(DiGeorge) defect.", "No thymus points to it."], (500, 470), "hl", frm=(110, 230))}
  {lab("l-p", -170, 130, ["The parathyroids are", "missing or small too"], (380, 250), "bad", frm=(110, 160))}
  {lab("l-c", -170, 130, ["so the calcium falls"], cls="bad")}
""")

save(102, "Truncus arteriosus and DiGeorge syndrome", "102", [
 Q("The question. On opening the chest of a 6-month-old with truncus arteriosus, there is no thymus. The repair goes on. What should the surgeon watch out for?",
   "Truncus repair, and **no thymus**. Watch out for"),
 A("The correct answer is {reveal}B. {state}Low calcium levels.",
   ["Aberrant parathyroid gland", "Low calcium levels", "Thymus in the middle mediastinum", "Hypermagnesaemia", "Tricuspid atresia"], 1,
   "Watch the **calcium**."),
 DIV,
 D("The missing glands",
   "{t}Truncus arteriosus is one of the conotruncal defects linked to the 22q11 deletion, DiGeorge syndrome. An absent thymus at operation points to it. {p}The parathyroid glands are missing or underdeveloped as well, {c}so the calcium is low. Watch for it, and treat it.",
   svg,
   [pulse("#thym", "t", times=3, scale=1.02, note="Absent thymus: suspect 22q11 deletion (DiGeorge)."), show("#l-t", at=0.3),
    hide("#pt", "p", dur=1.4, note="Parathyroid hypoplasia or aplasia."), hide("#l-t", dur=0.2), show("#l-p", at=0.3),
    to("#caf", "c", attr=gset(300, 300, 0.2), dur=2.0, note="Hypocalcaemia; immunodeficiency: irradiate blood."), hide("#l-p", dur=0.2), show("#l-c", at=0.3), show("#b-i", at=1.6, pop=True)],
   hidden=["#l-t", "#l-p", "#l-c", "#b-i"]),
 P("Two things to remember",
   "{a}Check and replace the calcium. {b}And immunity is depressed, so blood must be irradiated, to prevent graft-versus-host disease.",
   [I("a", "**Calcium**: check and replace", icon="check"), I("b", "**Irradiated** blood products", icon="check")]),
 R("Take home. {a}No thymus, no parathyroids. {answer}Watch for low calcium.",
   [("a", "Absent thymus: **22q11**, low Ca, irradiated blood")],
   "B · **Low calcium**"),
])
