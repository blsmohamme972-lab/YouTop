from sb import *
from parts import *

svg = SVG("120 30 660 1000", f"""
  {lv_long(LVD)}
  <path id="scar" class="neutral" d="{SCAR}"/>
  <path id="loop" fill="none" stroke="none" d="M300 700 C380 778 520 778 600 700 C560 802 340 802 300 700 Z"/>
  <g id="l-sc"><text class="s" x="450" y="560" text-anchor="middle">scar:</text><text class="s" x="450" y="594" text-anchor="middle">no contraction</text></g>
  <g id="l-re"><text class="bad" x="450" y="556" text-anchor="middle">re-entry</text><text class="bad" x="450" y="596" text-anchor="middle">circuit</text></g>
  <text id="l-end" class="good" x="450" y="500" text-anchor="middle">scar excluded</text>
  <text class="mono" x="140" y="870">RHYTHM</text>
  <path id="sin" class="ln-sysB" stroke-width="5" fill="none" d="{ecg(140, 965, 620, 4)}"/>
  <path id="vt" class="ln-accent" stroke-width="5" fill="none" d="{vt(140, 965, 620, 9, 34)}"/>
  <path id="sin2" class="ln-sysB" stroke-width="5" fill="none" d="{ecg(140, 965, 620, 4)}"/>
""")
pre = [to("#pa", x=-70, y=20, dur=0.01), to("#pp", x=70, y=20, dur=0.01)]

save(259, "Surgical ventricular restoration", "52.4", [
 Q("The question. Which of the following is not a goal of surgical ventricular restoration?",
   "Which is **not** a goal of **surgical ventricular restoration**?"),
 A("The correct answer is {reveal}E. {state}Nonfunctional myocardium is never kept to prevent arrhythmias: the scar is where they start.",
   ["Revascularization of all viable territories", "A reduction in the size of nonfunctional anteroseptal myocardium", "Repair of concomitant valvular regurgitation",
    "Recreation of the elliptical shape of the LV", "Retention of nonfunctional myocardium to prevent arrhythmias"], 4,
   "**Retaining nonfunctional myocardium** is not a goal: scar causes arrhythmia, it does not prevent it."),
 DIV,
 D("The scar is not silent",
   "{s}A scar does not contract, but it is not electrically quiet. {v}Strands of living muscle at its border let an impulse circle, and that is ventricular tachycardia. {x}So restoration excludes the scar. {d}If arrhythmia remains, ablation or a defibrillator is added.",
   svg,
   pre + [drw("#sin", "s", dur=1.6, note="Dead wall: no contraction, wasted volume."), show("#l-sc"),
    flow("#loop", "v", until="x", count=3, dur=1.3, color="#E8472A", r=9, note="A re-entry circuit at the scar border: ventricular tachycardia."),
    hide("#l-sc", dur=0.3), show("#l-re", at=0.2), hide("#sin", at=0.3, dur=0.3), drw("#vt", at=0.5, dur=1.4),
    hide("#l-re", "x", dur=0.3), hide("#scar", dur=0.6), hide("#vt", dur=0.4)]
   + lv_morph(to, LVR, 1.5, note="The scar is excluded, never kept.") + [drw("#sin2", at=0.9, dur=1.4), show("#l-end", at=1.3),
    pulse("#sin2", "d", times=1, scale=1.0, note="Persisting arrhythmia: ablation at surgery, or a defibrillator.")]),
 TB("The real goals",
    "{a}Revascularise every viable territory. {b}Reduce the nonfunctional anteroseptal wall. {c}Repair valve regurgitation. {d}Restore the elliptical shape.",
    ["Goal", "How"],
    [ROW(["Revascularise", "Bypass all viable territories"], "a"), ROW(["Reduce", "Exclude the anteroseptal scar"], "b"),
     ROW(["Repair", "Correct mitral regurgitation"], "c"), ROW(["Reshape", "An elliptical ventricle again"], "d"),
     ROW(["Retain dead myocardium", "{-Not a goal-}"], None, True)]),
 R("Take home. {a}Revascularise, reduce, repair, reshape. {answer}Nonfunctional myocardium is not retained.",
   [("a", "**Revascularise, reduce, repair, reshape**")],
   "E · **Retention of nonfunctional myocardium**"),
])
