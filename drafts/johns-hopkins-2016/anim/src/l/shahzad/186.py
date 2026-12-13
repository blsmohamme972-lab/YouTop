from sb import *
from atlas import *
from parts import badge, ecg
from spasm import ste, RINGS

svg = SVG("-60 0 1400 1000", ext() + RINGS + f"""
  <path id="nl" d="{ecg(80, 920, 420, 3)}" fill="none" stroke="#2F7D5B" stroke-width="5"/>
  <path id="st" d="{ste(560, 920, 520, 3)}" fill="none" stroke="#C0392B" stroke-width="5"/>
  {badge("bp", 960, 560, "BP 70/40", "#C0392B")}
  <path id="dr" d="M1100 40 C1000 120 700 200 520 330 C470 380 420 460 380 540" fill="none" stroke="none"/>
  {lab("l-s", 960, 300, ["2 hours after bypass:", "a NORMAL coronary", "clamps itself shut"], (360, 574), "bad", frm=(954, 294))}
  {lab("l-e", 960, 300, ["marked ST elevation", "and collapse of the", "blood pressure"], cls="bad")}
  {lab("l-d", 960, 300, ["relax it: nitroglycerin", "and a calcium blocker,", "even with a low BP"], cls="good")}
""")

save(186, "Coronary spasm after CABG", "186", [
 Q("The question. Two hours after bypass surgery, a woman with known coronary spasm develops marked S T elevation and a blood pressure of seventy over forty. Initial treatment should include infusion of what?",
   "2 h after **CABG**: **ST elevation**, BP **70/40**, known spasm. Initial treatment?", facts=["50-year-old woman", "History of coronary spasm", "ST elevation, BP 70/40"]),
 A("The correct answer is {reveal}E. {state}Nitroglycerin and sublingual nifedipine.",
   ["Amrinone and nitroglycerin", "Dobutamine and nitroglycerin", "Dopamine and verapamil", "Epinephrine and sublingual nifedipine", "Nitroglycerin and sublingual nifedipine"], 4,
   "**Nitroglycerin + nifedipine**."),
 DIV,
 D("Relax the artery",
   "{s}Spasm after bypass comes early, often within two hours. It strikes a normal coronary artery, which closes by its own contraction. {e}The signs are marked S T elevation and a collapse of the blood pressure. {d}The aim is to relax it with vasodilators: nitroglycerin and a calcium channel blocker, given even though the pressure is low.",
   svg,
   [show("#sp", "s", pop=True, note="Early spasm of a normal coronary artery."), pulse("#sp", at=0.5, times=3, scale=1.15), show("#l-s", at=0.3),
    drw("#nl", "e", dur=1.0), drw("#st", at=0.8, dur=1.6, note="Marked ST elevation with severe hypotension."), show("#bp", at=1.6, pop=True), hide("#l-s", dur=0.2), show("#l-e", at=0.3),
    flow("#dr", "d", count=6, dur=1.6, color="#2F7D5B", r=10, note="Vasodilators: nitroglycerin + calcium channel blocker."), to("#sp", at=1.8, scale=1.6, opacity=0, dur=1.2), hide("#bp", at=2.6, dur=0.4), hide("#l-e", dur=0.2), show("#l-d", at=0.3)],
   hidden=["#sp", "#nl", "#st", "#bp", "#l-s", "#l-e", "#l-d"]),
 WN("{a}Inotropes such as amrinone or dobutamine, {c}and pressors such as dopamine, do not treat the spasm. {d}Epinephrine is the tempting one: a vasoconstricting catecholamine, it can make the spasm worse.",
    [W("a", "Amrinone, dobutamine", "Do not **treat** the spasm."), W("c", "Dopamine", "A pressor: no relief of spasm."), W("d", "Epinephrine", "A **vasoconstrictor**: can worsen it.")]),
 R("Take home. {a}Early ST elevation and collapse after bypass: think of spasm. {answer}Relax it with nitroglycerin and nifedipine.",
   [("a", "Spasm: **vasodilate**, despite low BP")],
   "E · **Nitroglycerin + nifedipine**"),
])
