from sb import *
from atlas import *

CAL = "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="#F2D97E" stroke="#7A6520" stroke-width="3"/>' for x, y in ((392, 590), (414, 560), (508, 590), (486, 560)))
TAV = f'<g id="tav"><rect x="380" y="520" width="140" height="130" rx="10" fill="#B8C2CC" opacity=".85" stroke="#4E545B" stroke-width="4"/>{"".join(f"<path d=\"M{x} 524 L{x + 35} 646 M{x + 35} 524 L{x} 646\" stroke=\"#4E545B\" stroke-width=\"3\"/>" for x in (384, 419, 454, 484))}</g>'
svg = SVG("120 60 1160 940", root(cx=450, y1=640) + CAL + f"""
  <path id="cat" d="M450 70 L450 560" fill="none" stroke="#4E545B" stroke-width="12" stroke-linecap="round"/>
  {TAV}
  {gauge("st", 880, 300, 110, 420, "#C0392B", "standard", 0.02)}{gauge("tf", 1060, 300, 110, 420, "#2F7D5B", "TF TAVR", 0.02)}
  <text class="s" x="1030" y="240" text-anchor="middle">risk of death a year</text>
  <text id="v1" x="935" y="290" text-anchor="middle" style="font-size:34px;font-weight:700;fill:#C0392B">≈60%</text>
  <text id="v2" x="1115" y="290" text-anchor="middle" style="font-size:34px;font-weight:700;fill:#2F7D5B">≈20%</text>
  {lab("l-a", 640, 120, ["severe aortic stenosis,", "unfit for surgery"], (450, 580), "bad", frm=(634, 114))}
  {lab("l-c", 640, 120, ["from the groin: a", "catheter up the femoral", "artery to the valve"], (450, 300), "hl", frm=(634, 114))}
""")

save(178, "PARTNER cohort B", "178", [
 Q("The question. In the PARTNER trial, patients with severe aortic stenosis who could not have surgery were randomised to transcatheter valve replacement or standard therapy. Which statement is correct?",
   "**PARTNER**: TAVR vs AVR (A) or vs standard therapy (B). Which is correct?"),
 A("The correct answer is {reveal}D. {state}In cohort B, transfemoral TAVR reduced the risk of death to about twenty percent a year.",
   ["Cohort A: better early survival after AVR", "Cohort A: most CV deaths after trans-apical TAVR", "Cohort B: standard therapy, 90% death a year",
    "Cohort B: TF TAVR cut death to 20% a year", "Cohort A: fewest non-CV deaths after AVR"], 3,
   "Transfemoral TAVR: **≈20% a year**."),
 DIV,
 D("A valve through the groin",
   "{a}Cohort B held patients with severe aortic stenosis who could not have surgery. {c}A catheter went up from the femoral artery in the groin, {v}and a new valve was opened inside the old one. {r}With standard therapy, the risk of death was about sixty percent a year. With transfemoral TAVR, about twenty.",
   svg,
   [show("#l-a", "a", note="Cohort B: severe AS, inoperable."), pulse("#root", at=0.4, times=2, scale=1.02),
    drw("#cat", "c", dur=1.6, note="Transfemoral route: via the femoral artery."), hide("#l-a", dur=0.2), show("#l-c", at=0.4),
    show("#tav", "v", dur=0.4), to("#tav", at=0.1, scale=1, dur=1.0), hide("#cat", at=1.2, dur=0.6),
    hide("#l-c", "r", dur=0.3), to("#stf", at=0.2, attr=gset(300, 420, 0.6), dur=1.4, note="Standard therapy ≈60%/year vs transfemoral TAVR ≈20%/year."), show("#v1", at=1.2), to("#tff", at=1.6, attr=gset(300, 420, 0.2), dur=1.2), show("#v2", at=2.6)],
   hidden=["#cat", "#tav", "#v1", "#v2", "#l-a", "#l-c"]),
 WN("{c}Standard therapy, often with a balloon valvuloplasty that does not last, carried about sixty percent a year, not ninety. {a}In cohort A, early survival was better after transfemoral TAVR, not after surgery; by two years it was similar.",
    [W("c", "90% a year on standard therapy", "About **60%** a year."), W("a", "Better early survival after AVR", "Better after **TF TAVR**; similar by 2 years.")]),
 R("Take home. {a}For inoperable aortic stenosis, a valve through the groin saves lives. {answer}Death fell from about sixty to about twenty percent a year.",
   [("a", "Standard **≈60%**/yr · TF TAVR **≈20%**/yr")],
   "D · TF TAVR: **≈20%** a year"),
])
