from sb import *
from atlas import *

BL = "M360 260 C250 260 190 340 200 440 C210 540 300 600 400 600 C500 600 590 540 600 440 C610 340 550 260 440 260 Z"
CATH = "M400 440 C400 560 400 640 400 720 C400 800 520 820 640 800 C700 790 740 760 760 720"
germ = lambda x, y: f'<g><circle cx="{x}" cy="{y}" r="13" fill="#7FB069" stroke="#3F6B2E" stroke-width="3"/><path d="M{x - 18} {y} L{x - 24} {y} M{x + 18} {y} L{x + 24} {y} M{x} {y - 18} L{x} {y - 24} M{x} {y + 18} L{x} {y + 24}" stroke="#3F6B2E" stroke-width="3" stroke-linecap="round"/></g>'
days = "".join(f'<g id="d{i}"><rect x="{60 + i * 62}" y="120" width="52" height="56" rx="10" fill="#FBF9F4" stroke="#8F8A80" stroke-width="3"/><text x="{86 + i * 62}" y="160" text-anchor="middle">{i + 1}</text></g>' for i in range(5))
svg = SVG("0 60 1000 860", f"""
  {DEFS}{days}<text class="s" x="60" y="104">days with a catheter</text>
  {vol(BL, "gold", "bl", lx=.35, ly=.25)}<text class="mono" x="400" y="330" text-anchor="middle">BLADDER</text>
  {tube("M400 600 L400 700", 54, "tis", "ur")}
  <g id="cath">{tube(CATH, 20, "fat", cap="round")}<circle cx="400" cy="470" r="34" fill="#FBF9F4" stroke="#A88C2E" stroke-width="4" opacity=".9"/>
    <rect x="720" y="700" width="150" height="170" rx="26" fill="#FBF3C9" stroke="#A88C2E" stroke-width="4"/><text class="s" x="795" y="800" text-anchor="middle">bag</text></g>
  <path id="fg" d="M760 720 C740 760 700 790 640 800 C520 820 400 800 400 720 C400 640 400 560 400 500" fill="none" stroke="none"/>
  <g id="germs">{germ(330, 400)}{germ(450, 380)}{germ(300, 500)}{germ(480, 500)}{germ(400, 380)}</g>
  {person(880, 640, "walker", "ven", 230)}
  {lab("l-g", 600, 300, ["bacteria climb", "the catheter"], (640, 792), "bad", frm=(700, 340))}
  {lab("l-r", 560, 240, ["Extubated, stable,", "mobile: take it out"], cls="good")}
""")

save(130, "Preventing hospital infection", "26.5", [
 Q("The question. Efforts to reduce nosocomial infections in patients after open heart surgery should include which of the following?",
   "Efforts to reduce **nosocomial infections** after open heart surgery should include:"),
 A("The correct answer is {reveal}C. {state}Remove the urinary catheter as soon as the patient is extubated, stable and mobile.",
   ["Routine central venous catheter changes every 72 h", "Continue antibiotics as long as the patient is ventilated", "Remove the urinary catheter once extubated, stable and mobile",
    "Avoid enteral or parenteral nutrition for critical patients beyond 5 days", "Insulin sliding scale only after extubation and a regular diet"], 2,
   "Remove the **urinary catheter** once extubated, stable and mobile."),
 DIV,
 D("Every day of a catheter",
   "{c}A urinary catheter is a road into the bladder. {g}Each day it stays, bacteria climb along it, and the risk of a urinary infection grows. {r}So once the patient is extubated, stable and walking, {o}the catheter comes out.",
   svg,
   [pulse("#cath", "c", note="A urinary catheter: a direct path from outside into the bladder."), show("#d0", pop=True),
    flow("#fg", "g", until="o", count=5, dur=3.0, color="#7FB069", r=9, note="The risk of urinary infection rises with every catheter day."), show("#d1, #d2, #d3, #d4", stagger=0.6, pop=True), show("#germs", at=1.6, stagger=0.4), show("#l-g", at=0.4),
    show("#walker", "r", note="Extubated, haemodynamically stable and mobile."), to("#walker", at=0.2, x=-70, dur=2.0, ease="none"), hide("#l-g", dur=0.2), show("#l-r", at=0.3),
    hide("#cath", "o", dur=0.9, note="Remove the catheter as soon as it is no longer needed."), hide("#germs", at=0.5, dur=0.8)],
   hidden=["#d0", "#d1", "#d2", "#d3", "#d4", "#germs", "#walker", "#l-g", "#l-r"]),
 WN("{a}Central lines are not changed on a schedule. {b}Prophylactic antibiotics are stopped early, not continued for as long as the patient is ventilated. {d}Nutrition is started early. {e}And glucose is controlled with insulin from the start.",
    [W("a", 0, "**No** routine line changes"), W("b", 1, "Antibiotics are **stopped early**"), W("d", 3, "Feed **early**"), W("e", 4, "Control glucose **from the start**")]),
 R("Take home. {a}Every device is a portal for infection: remove each one as soon as it is not needed. {answer}Remove the urinary catheter once the patient is extubated, stable and mobile.",
   [("a", "Fewer **device days**, fewer infections")],
   "C · **Remove the urinary catheter** early"),
])
