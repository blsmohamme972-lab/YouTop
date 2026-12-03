from sb import *
from parts import *

LVR = dict(LVD); LVR.update(wall="M236 300 C226 520 300 690 450 700 C600 690 674 520 664 300 Z", cav="M276 300 C268 500 330 650 450 656 C570 650 632 500 624 300 Z",
           la="M276 300 L290 170 C300 96 600 96 610 170 L624 300 Z", law="M238 300 L252 164 C262 54 638 54 648 164 L662 300 Z",
           ant="M276 300 L452 336", post="M624 300 L448 336", ca="M452 336 L372 560", cp="M448 336 L528 560", pa=(0, -40), pp=(0, -40))
svg = SVG("120 30 660 880", f"""
  {lv_long(LVD)}
  <path id="scar" class="neutral" d="M262 610 C320 720 400 772 450 774 C500 772 580 720 638 610 C690 640 560 808 450 810 C340 808 210 640 262 610 Z"/>
  <path id="ring" class="suture" stroke-dasharray="10 9" d="M262 610 C340 660 560 660 638 610"/>
  <path id="patch" class="ln-sysA" stroke-width="18" stroke-linecap="round" d="M300 668 C380 700 520 700 600 668"/>
  <g id="l-scar"><circle class="dot" cx="450" cy="792" r="6"/><path class="lead" d="M450 792 L450 846"/><text x="450" y="886" text-anchor="middle">scar: does not contract</text></g>
  <g id="l-patch"><circle class="dot" cx="450" cy="692" r="6"/><path class="lead" d="M450 692 L560 790"/><text class="hl" x="570" y="802">patch</text></g>
  <text id="l-end" class="good" x="450" y="500" text-anchor="middle">smaller, elliptical</text>
""")
pre = [to("#pa", x=-70, y=20, dur=0.01), to("#pp", x=70, y=20, dur=0.01)]

save(257, "Surgical ventricular restoration", "52.2", [
 Q("The question. Which of the following is not an indication for surgical ventricular restoration?",
   "Which is **not** an indication for **surgical ventricular restoration** (SVR)?"),
 A("The correct answer is {reveal}D: reduced right ventricular function. {state}A weak right ventricle is a risk of the operation, not a reason for it.",
   ["Asynergy of greater than 35 percent of the LV", "Enlarged LV with end-diastolic volume index above 120 mL/m2", "Akinetic anterior wall",
    "Reduced right ventricular function", "Clinical evidence of CHF"], 3,
   "**Reduced right ventricular function** is not an indication: it argues against restoration."),
 DIV,
 D("What restoration does",
   "{s}After an anterior infarct, part of the dilated ventricle is scar that no longer contracts. {r}The surgeon opens the scar, and runs a stitch round the border where living muscle begins. {p}A patch closes that ring, and the scar is left outside. {e}The ventricle is smaller and elliptical again.",
   svg,
   pre + [pulse("#scar", "s", times=1, scale=1.02, note="Akinetic or dyskinetic wall: wasted volume."), show("#l-scar"),
    hide("#l-scar", "r", dur=0.3), drw("#ring", dur=1.0, note="A purse-string at the edge of the scar."),
    show("#patch", "p", note="The patch excludes the scar from the cavity."), show("#l-patch", at=0.3),
    hide("#l-patch", "e", dur=0.3), hide("#scar", dur=0.6), hide("#ring", dur=0.4), to("#patch", y=-22, opacity=0, dur=1.2)]
   + lv_morph(to, LVR, 1.6, note="Volume and wall stress fall; the remaining muscle works better.") + [show("#l-end", at=1.4)],
   hidden=["#patch"]),
 TB("Who is a candidate",
    "{a}An anterior infarct with an akinetic or dyskinetic wall. {b}More than 35 percent of the ventricle not contracting. {c}A large ventricle, and symptoms of heart failure. {d}Not a failing right ventricle.",
    ["Finding", "For restoration?"],
    [ROW(["Akinetic or dyskinetic anterior wall", "{+Yes+}"], "a"), ROW(["Asynergy above 35 percent", "{+Yes+}"], "b"),
     ROW(["EDV index above 120 mL/m2, heart failure", "{+Yes+}"], "c"), ROW(["Reduced right ventricular function", "{-No: a risk factor-}"], "d", True)]),
 R("Take home. {a}Restoration removes scar from a large left ventricle. {answer}Reduced right ventricular function is not an indication.",
   [("a", "Scar excluded: a **smaller, elliptical** left ventricle")],
   "D · **Reduced right ventricular function**"),
])
