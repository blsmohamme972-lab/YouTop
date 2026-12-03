from sb import *

def crimps(x0, x1, y0, y1):
    return "".join(f'<path d="M{x0} {y} L{x1} {y}" stroke="#CDBE9A" stroke-width="3"/>' for y in range(y0, y1, 26))
GR = 'fill="none" stroke="#F1E7CF" stroke-width="18" stroke-linecap="butt"'
NAT = 'fill="none" stroke="#C98A8A" stroke-width="16" stroke-linecap="round"'
CUSP = 'fill="none" stroke="#F3E3C3" stroke-width="10" stroke-linecap="round"'
YL0, YL1 = "M590 500 L590 600", "M590 500 L552 600"
YR0, YR1 = "M750 500 L750 600", "M750 500 L788 600"
YLUM0 = "M590 190 L750 190 L750 500 L750 600 L590 600 L590 500 Z"
YLUM1 = "M590 190 L750 190 L750 500 L788 600 L552 600 L590 500 Z"

svg = SVG("40 90 820 700", f"""
  <!-- David: reimplantation -->
  <text x="230" y="130" text-anchor="middle" class="hl">David</text><text x="230" y="164" text-anchor="middle" class="s">reimplantation</text>
  <path d="M150 190 L310 190 L310 600 L150 600 Z" fill="#5E1418"/>
  <g id="dg"><path d="M150 190 L150 606" {GR}/><path d="M310 190 L310 606" {GR}/>{crimps(141, 159, 204, 600)}{crimps(301, 319, 204, 600)}</g>
  <path d="M160 588 L230 518" {CUSP}/><path d="M300 588 L230 518" {CUSP}/>
  <path id="dsut" d="M141 606 L319 606" fill="none" stroke="#4ADE80" stroke-width="8" stroke-dasharray="12 9" stroke-linecap="round"/>
  <path class="muscle" d="M130 612 L330 612 L312 690 L148 690 Z"/><text class="mono" x="230" y="664" text-anchor="middle" style="fill:rgba(255,255,255,.85)">LV</text>
  <g id="l-d"><text class="good" x="230" y="736" text-anchor="middle">Annulus held</text><text class="good" x="230" y="772" text-anchor="middle">by the graft</text></g>
  <!-- Yacoub: remodelling -->
  <text x="670" y="130" text-anchor="middle" class="hl">Yacoub</text><text x="670" y="164" text-anchor="middle" class="s">remodelling</text>
  <path id="ylum" d="{YLUM0}" fill="#5E1418"/>
  <path id="yl" d="{YL0}" {NAT}/><path id="yr" d="{YR0}" {NAT}/>
  <g id="yg"><path d="M590 190 L590 512" {GR}/><path d="M750 190 L750 512" {GR}/>{crimps(581, 599, 204, 506)}{crimps(741, 759, 204, 506)}
    <path d="M581 512 L599 512 M741 512 L759 512" fill="none" stroke="#4ADE80" stroke-width="8" stroke-linecap="round"/></g>
  <path id="yc1" d="M600 588 L670 518" {CUSP}/><path id="yc2" d="M740 588 L670 518" {CUSP}/>
  <path class="muscle" d="M540 612 L800 612 L782 690 L558 690 Z"/><text class="mono" x="670" y="664" text-anchor="middle" style="fill:rgba(255,255,255,.85)">LV</text>
  <path id="leak" d="M670 300 L670 560 L670 660" fill="none"/>
  <g id="l-y0"><text x="670" y="736" text-anchor="middle">Annulus</text><text x="670" y="772" text-anchor="middle">left free</text></g>
  <g id="l-y1"><text class="bad" x="670" y="736" text-anchor="middle">It dilates:</text><text class="bad" x="670" y="772" text-anchor="middle">late regurgitation</text></g>
""")

save(195, "Aortic aneurysm surgery", "39.5", [
 Q("The question. Which statement is true of outcomes after surgery for aortic aneurysm?",
   "Which is **true** for **outcomes after surgery** for aortic aneurysm?"),
 A("The correct answer is {reveal}A: operative mortality for ascending aortic replacement is less than 5 percent. {state}Elective replacement of the ascending aorta is a low-risk operation.",
   ["Operative mortality for ascending aortic replacement is less than 5 percent", "Long-term survival is not affected by dissection in Marfan patients",
    "The ideal patient for a valve-sparing operation has an aortic annulus exceeding 29 mm",
    "There is less aortic insufficiency after the Yacoub operation than after the David",
    "Chronic dissection is associated with higher mortality after arch replacement"], 0,
   "Elective replacement of the ascending aorta carries an operative mortality **below 5%**."),
 DIV,
 F("The operation", "{an}An aneurysm of the ascending aorta {gr}is replaced with a Dacron tube, {frm}from the commissures {upto}to just below the innominate artery.",
   "lib:images/kirklin-5e/fig-23.13.jpg", "Kirklin/Barratt-Boyes Cardiac Surgery, 5th ed., Fig. 23.13",
   [M("ring", "an", x=0.2, y=0.62, r=0.16, label="Ascending aortic aneurysm", tone="bad", side="bottom"),
    M("ring", "gr", x=0.69, y=0.68, r=0.14, label="Dacron tube graft", tone="good", side="bottom"),
    M("pointer", "frm", x=0.70, y=0.845, label="From the commissures", side="bottom"),
    M("pointer", "upto", x=0.68, y=0.53, label="To the innominate artery", side="top")]),
 D("When the valve is spared",
   "There are two valve-sparing operations. {david}In David's reimplantation, the valve is sewn inside the graft, which also holds the annulus. {yacoub}In Yacoub's remodelling, the graft is sewn to the sinuses, and the annulus is left free. {years}With time it can dilate, so regurgitation is commoner after Yacoub.",
   svg,
   [show("#dg", "david", note="Reimplantation (David): the valve sits inside the graft."), drw("#dsut", dur=0.8, at=0.6), show("#l-d", at=0.9),
    show("#yg", "yacoub", note="Remodelling (Yacoub): the graft is sewn to the sinuses, above the annulus."), show("#l-y0", at=0.8),
    hide("#l-y0", "years", dur=0.3),
    to("#yl", attr={"d": YL1}, stroke="#F87171", dur=1.6, note="Years later, the free annulus can dilate: the cusps part."),
    to("#yr", attr={"d": YR1}, stroke="#F87171", dur=1.6), to("#ylum", attr={"d": YLUM1}, dur=1.6),
    to("#yc1", attr={"d": "M564 588 L648 530"}, dur=1.6), to("#yc2", attr={"d": "M776 588 L692 530"}, dur=1.6),
    flow("#leak", count=5, dur=1.2, at=1.4), show("#l-y1", at=1.2)]),
 WN("{b}In Marfan syndrome, dissection does shorten survival. {c}Valve-sparing surgery works best when the annulus is not dilated. {d}And regurgitation is commoner after Yacoub, not David.",
   [W("b", 1, "Dissection does shorten survival in Marfan syndrome"), W("c", 2, "Valve-sparing works best with a normal-sized annulus"),
    W("d", 3, "More late regurgitation after Yacoub than David")]),
 R("Take home. {a}A graft that holds the annulus protects the spared valve. {answer}Ascending aortic replacement: operative mortality below 5 percent.",
   [("a", "A graft that **holds the annulus** protects the spared valve")],
   "A · Ascending aortic replacement: operative mortality **below 5%**"),
])
