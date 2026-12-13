from sb import *
from atlas import *
from parts import plaque

def qbeat(x0, y, n, w=110, h=70, q=False):
    d = f"M{x0} {y}"
    for k in range(n):
        x = x0 + k * w
        d += f" L{x + 20} {y} q6 -10 12 0 L{x + 40} {y}" + (f" l4 {h * .55:.0f} l6 {-h * .3:.0f}" if q else f" l3 {h * .1:.0f}") + f" l6 {-h * .9:.0f} l6 {h:.0f} l4 0 L{x + 80} {y} q10 -18 20 0 L{x + w} {y}"
    return d
svg = SVG("-60 30 1420 900", ext() + plaque("oc", 330, 610, 15) + f"""
  <path id="inf" d="M330 680 C400 760 520 820 620 840 C560 880 420 880 360 840 C330 800 320 740 330 680 Z" fill="#8C7A8F" opacity=".55"/>
  <g id="ecg"><text class="s" x="900" y="560">II</text><path d="{qbeat(940, 590, 3, q=True)}" fill="none" stroke="#25282D" stroke-width="4"/>
   <text class="s" x="900" y="680">III</text><path d="{qbeat(940, 710, 3, q=True)}" fill="none" stroke="#C0392B" stroke-width="5"/>
   <text class="s" x="900" y="800">aVF</text><path d="{qbeat(940, 830, 3, q=True)}" fill="none" stroke="#25282D" stroke-width="4"/></g>
  {lab("l-i", 910, 140, ["the right coronary closes:", "an inferior infarction"], (330, 610), "bad")}
  {lab("l-b", 910, 300, ["vagal reflex and nodal", "ischaemia: bradycardia,", "hypotension"], cls="bad")}
""")

save(137, "An inferior infarction after aortic surgery", "137", [
 Q("The question. After aneurysm repair, a sixty-six-year-old has chest pain, sweating, bradycardia and hypotension. Which statement is true?", "Chest pain, **bradycardia**, hypotension after AAA repair: which is true?"),
 A("The answer is {reveal}A. {state}If it is an infarction, the ECG most likely shows a prominent Q in lead three.",
   ["Prominent Q in lead III", "A Q wave means subendocardial", "CK alone is diagnostic", "Bradycardia: think of something else"], 0, "**Q in lead III**."),
 DIV,
 D("The bottom of the heart",
   "{i}Pain with bradycardia and hypotension suggests an inferior infarction, usually from the right coronary artery. {b}Bradycardia is common here, from vagal reflexes and ischaemia of the AV node. {q}The ECG shows Q waves in the inferior leads: two, three, and aVF.",
   svg,
   [show("#oc", "i", pop=True), show("#inf", at=0.3, dur=0.8, note="Inferior MI: right coronary."), show("#l-i", at=0.6),
    show("#l-b", "b", at=0.2, note="Bradycardia is common in inferior MI."),
    show("#ecg", "q", dur=0.4), drw("#ecg path", at=0.2, dur=1.6, note="Q waves in II, III and aVF.")],
   hidden=["#oc", "#inf", "#ecg", "#l-i", "#l-b"]),
 WN("{b}A Q wave marks a transmural infarction, not a subendocardial one. {c}Creatine kinase alone is not diagnostic, especially after an operation. {d}Bradycardia is common with an inferior infarction.",
    [W("b", "Q wave: subendocardial", "**Transmural**."), W("c", "CK alone", "**Not** diagnostic."), W("d", "Bradycardia rare", "**Common** inferiorly.")]),
 R("Take home. {a}Slow pulse, low pressure, Q in lead three: inferior infarction. {answer}A.",
   [("a", "Inferior MI: **II, III, aVF**")],
   "A · **Q in lead III**"),
])
