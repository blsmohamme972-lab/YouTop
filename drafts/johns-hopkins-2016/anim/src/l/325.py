from sb import *
from atlas import *
from parts import vt

BK = "M700 252 L566 270 C516 308 480 350 466 404 C452 480 430 600 400 700"
row = lambda k, t: f'<g id="r{k}"><circle class="accent" cx="900" cy="{300 + k * 84}" r="9"/><text class="bad" x="924" y="{311 + k * 84}">{t}</text></g>'
svg = SVG("100 40 1200 950", f"""
  {DEFS}{heart("repaired")}
  <path id="bk" fill="none" stroke="none" d="{BK}"/>
  <g id="pinch"><path class="accent" d="M428 404 L452 396 L446 420 Z"/><path class="accent" d="M512 356 L488 352 L498 374 Z"/></g>
  <path id="vt" class="ln-accent" stroke-width="5" fill="none" d="{vt(900, 700, 330, 7, 26)}"/>
  <text class="mono" x="900" y="230">LATE PROBLEMS</text>
  {row(0, "Pulmonary regurgitation")}{row(1, "RV dilation, dysfunction")}{row(2, "Pulmonary stenosis")}{row(3, "Arrhythmias, sudden death")}
  <g id="ok"><circle cx="646" cy="500" r="64" fill="none" stroke="#3E8F6E" stroke-width="6" stroke-dasharray="4 12" stroke-linecap="round"/></g>
  <g id="l-ok"><text class="good big" x="900" y="800">Mitral valve: spared</text><text class="s" x="900" y="840">the left side is not the problem</text></g>
  <g id="pvr"><ellipse cx="470" cy="408" rx="34" ry="11" transform="rotate(14 470 408)" fill="none" stroke="#9A7420" stroke-width="12"/><ellipse cx="470" cy="408" rx="34" ry="11" transform="rotate(14 470 408)" fill="none" stroke="#E6B94F" stroke-width="6"/></g>
  <g id="l-pv"><text class="good big" x="900" y="800">New pulmonary valve</text><text class="s" x="900" y="840">many need one; lifelong follow-up</text></g>
""")
H = ["#pinch", "#vt", "#r0", "#r1", "#r2", "#r3", "#ok", "#l-ok", "#pvr", "#l-pv"]

save(325, "Tetralogy of Fallot", "68.5", [
 Q("The question. What is not a late problem among long term survivors of tetralogy repair?",
   "What is **not** a late problem among long-term survivors of tetralogy repair?"),
 A("The correct answer is {reveal}A: mitral insufficiency. {state}The late problems are all on the right side.",
   ["Mitral insufficiency", "RV dysfunction", "Arrhythmias", "Sudden death", "Pulmonary stenosis"], 0,
   "**Mitral insufficiency** is not a typical late problem."),
 DIV,
 D("Years later, on the right",
   "{r}The repair often leaves the pulmonary valve leaking. Year after year, blood falls back into the right ventricle. {d}The ventricle dilates, and weakens. {s}The outflow can narrow again. {a}And the stretched, scarred muscle breeds arrhythmias, even sudden death.",
   svg,
   [flow("#bk", "r", until="s", count=5, dur=1.8, color="#E8472A", r=9, note="Pulmonary regurgitation: blood falls back in diastole."), show("#r0", at=0.4),
    to("#rv", "d", attr={"d": RV_DIL}, dur=2.0, note="Volume load: the right ventricle dilates and fails."), to("#vent path", attr={"d": VENT_DIL}, dur=2.0), show("#r1", at=0.6),
    show("#pinch", "s", pop=True, note="Residual or recurrent pulmonary stenosis."), show("#r2", at=0.3),
    show("#vt", "a", note="Atrial and ventricular arrhythmias; sudden death."), drw("#vt", dur=1.4), show("#r3", at=0.3)],
   hidden=H),
 D("And the left side?",
   "{m}The mitral valve was never part of the lesion, and it is not part of the late story. {f}What these patients need is follow up for life, and many, in time, a new pulmonary valve.",
   svg.replace(f'd="{RVP}"', f'd="{RV_DIL}"').replace(VENT, VENT_DIL),
   [show("#ok", "m", note="Mitral insufficiency is not a late problem of tetralogy repair."), pulse("#mv", at=0.4), show("#l-ok", at=0.5),
    hide("#l-ok", "f", dur=0.3), hide("#ok", dur=0.3), show("#pvr", at=0.4, pop=True, note="Lifelong follow-up; many need pulmonary valve replacement."), show("#l-pv", at=0.8),
    to("#rv", at=1.6, attr={"d": RVP}, dur=1.8), to("#vent path", at=1.6, attr={"d": VENT}, dur=1.8)],
   hidden=["#pinch", "#vt", "#ok", "#l-ok", "#pvr", "#l-pv"]),
 R("Take home. {a}After tetralogy repair, watch the right side for life. {answer}Mitral insufficiency is not one of the late problems.",
   [("a", "Late problems are **right-sided**: PR, RV failure, PS, arrhythmia")],
   "A · **Mitral insufficiency**"),
])
