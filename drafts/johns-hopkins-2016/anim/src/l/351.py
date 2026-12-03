from sb import *
from atlas import *

RL = "M230 290 A190 190 0 0 1 230 670 A190 190 0 0 1 230 290"
RR = "M710 290 A190 190 0 0 0 710 670 A190 190 0 0 0 710 290"
X1 = "M710 290 A190 190 0 0 0 520 480 L420 480 A190 190 0 0 1 230 670 A190 190 0 0 1 40 480 A190 190 0 0 1 230 290"
X2 = "M230 290 A190 190 0 0 1 420 480 L520 480 A190 190 0 0 0 710 670 A190 190 0 0 0 900 480 A190 190 0 0 0 710 290"
PILL = "M165 248 L295 248 C308 248 315 255 315 268 L315 312 C315 325 308 332 295 332 L165 332 C152 332 145 325 145 312 L145 268 C145 255 152 248 165 248 Z"
VNT = lambda x: f"M{x - 76} 640 C{x - 76} 590 {x + 76} 590 {x + 76} 640 C{x + 76} 706 {x + 34} 748 {x} 762 C{x - 34} 748 {x - 76} 706 {x - 76} 640 Z"
svg = SVG("0 170 940 760", f"""
  {DEFS}
  {tube(RL, 44, "ven", "sys")}{tube(RR, 44, "art", "pul")}
  <g id="br">{tube("M440 480 L500 480", 34, "mix")}</g>
  {vol(PILL, "tis", "body")}<text x="230" y="302" text-anchor="middle" style="font-weight:700">body</text>
  {vol("M700 236 C668 232 636 268 632 322 C630 344 660 348 700 338 Z", "lung")}{vol("M720 236 C752 232 784 268 788 322 C790 344 760 348 720 338 Z", "lung")}
  <text x="710" y="212" text-anchor="middle" style="font-weight:700">lungs</text>
  {vol(VNT(230), "mus", "rvx")}<text x="230" y="686" text-anchor="middle" style="font-weight:700">RV</text>
  {vol(VNT(710), "mus", "lvx")}<text x="710" y="686" text-anchor="middle" style="font-weight:700">LV</text>
  <text class="mono" x="230" y="490" text-anchor="middle">AORTA</text><text class="mono" x="710" y="474" text-anchor="middle">PULMONARY</text><text class="mono" x="710" y="508" text-anchor="middle">ARTERY</text>
  <path id="fl" fill="none" stroke="none" d="{RL}"/><path id="fr" fill="none" stroke="none" d="{RR}"/><path id="x1" fill="none" stroke="none" d="{X1}"/><path id="x2" fill="none" stroke="none" d="{X2}"/>
  <g id="stop"><path d="M448 446 L492 514 M492 446 L448 514" fill="none" stroke="#E8472A" stroke-width="9" stroke-linecap="round"/></g>
  <ellipse id="bal" cx="470" cy="480" rx="30" ry="22" fill="#FBF9F4" fill-opacity=".9" stroke="#6F6A60" stroke-width="3.5"/>
  <g id="l-1"><text class="big" x="470" y="850" text-anchor="middle">Two closed loops, side by side</text></g>
  <g id="l-2"><text class="good big" x="470" y="850" text-anchor="middle">Only crossing blood counts</text><text class="s" x="470" y="892" text-anchor="middle">left-to-right shunt = effective systemic flow</text></g>
  <g id="l-3"><text class="bad big" x="470" y="850" text-anchor="middle">No bridge, no oxygen</text></g>
  <g id="l-4"><text class="good big" x="470" y="850" text-anchor="middle">Keep the bridge open</text><text class="s" x="470" y="892" text-anchor="middle">prostaglandin, and a balloon septostomy</text></g>
""")
H = ["#br", "#stop", "#bal", "#l-1", "#l-2", "#l-3", "#l-4"]

save(351, "Transposition of the great arteries", "74.2", [
 Q("The question. Which is correct regarding the pathophysiology of transposition of the great arteries?",
   "Which is correct regarding the **pathophysiology of TGA**?"),
 A("The correct answer is {reveal}B. {state}The effective systemic blood flow equals the amount of anatomic left to right shunting.",
   ["Deoxygenated blood cycles from the LV to the PA", "Effective systemic blood flow equals the amount of anatomic left-to-right shunting",
    "In D-TGA with IVS, there is no need for PGE1", "If uncorrected, LV deconditioning will occur within 1 to 2 weeks in D-TGA/IVS",
    "The LV in D-TGA/VSD/PS will become deconditioned within 3 to 6 months"], 1,
   "**Effective systemic flow** = the anatomic **left-to-right shunt**."),
 DIV,
 D("Two circuits that never meet",
   "{l}In transposition, the right ventricle pumps blue blood to the body, and gets it straight back. {r}The left ventricle sends red blood to the lungs, and gets that back too. {b}Only blood that crosses from left to right, through an atrial opening, a septal defect or the duct, carries oxygen to the body. {e}That shunt is the effective systemic flow.",
   svg,
   [flow("#fl", "l", until="b", count=8, dur=3.4, color="#2C3670", r=9, note="Systemic loop: right ventricle, aorta, body, and back."), pulse("#rvx", at=0.2),
    flow("#fr", "r", until="b", count=8, dur=3.4, color="#7A1810", r=9, note="Pulmonary loop: left ventricle, lungs, and back."), pulse("#lvx", at=0.2), show("#l-1", at=0.6),
    hide("#l-1", "b", dur=0.3), show("#br", pop=True, note="Mixing through an ASD, a VSD or the ductus."), flow("#x1", at=0.4, until="e", count=6, dur=3.6, color="#7A1810", r=9),
    show("#l-2", "e", note="Anatomic left-to-right shunt = effective systemic flow = effective pulmonary flow."), flow("#x1", count=4, dur=3.6, color="#7A1810", r=9), flow("#x2", count=4, dur=3.6, color="#2C3670", r=9)],
   hidden=H),
 D("When the bridge closes",
   "{c}With an intact septum, the duct closes, and the bridge is gone: no oxygen reaches the body. {p}Prostaglandin reopens the duct, and a balloon septostomy tears an opening between the atria.",
   svg,
   [show("#br", "c", dur=0.2), to("#br", at=0.8, opacity=0.25, dur=1.0, note="Intact septum and a closing duct: no mixing."), show("#stop", at=1.4, pop=True), show("#l-3", at=1.4),
    flow("#fl", at=0.3, until="p", count=8, dur=3.4, color="#2C3670", r=9),
    hide("#stop, #l-3", "p", dur=0.3), to("#br", opacity=1, dur=0.6, note="Prostaglandin E1 and balloon atrial septostomy restore mixing."), show("#bal", at=0.9, pop=True), to("#bal", at=1.5, scale=1.5, transformOrigin="50% 50%", repeat=1, yoyo=True, dur=0.6),
    show("#l-4", at=0.8), flow("#x1", at=1.2, count=5, dur=3.6, color="#7A1810", r=9)],
   hidden=H),
 WN("{a}The blood cycling from the left ventricle to the lungs is oxygenated. {d}The left ventricle takes several weeks to decondition, {e}and a septal defect with pulmonary stenosis keeps it trained.",
    [W("a", 0, "LV to PA: **oxygenated** blood"), W("d", 3, "Deconditioning takes **several weeks**"), W("e", 4, "VSD with PS: the LV **stays trained**")]),
 R("Take home. {a}Two loops in parallel, joined only by mixing. {answer}The effective systemic flow equals the anatomic left to right shunt.",
   [("a", "Intact septum: **prostaglandin** and septostomy")],
   "B · **Systemic flow = left-to-right shunt**"),
])
