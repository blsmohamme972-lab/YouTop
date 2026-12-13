from sb import *
from atlas import *
from h4 import h4
from pace import gen, lead, LEAD_V, LEAD_A

svg = SVG("-200 30 1480 900", h4() + gen() + lead("lv", LEAD_V) + lead("la", LEAD_A) + f"""
  <path id="ret" d="M380 700 C420 600 470 500 420 400 C390 350 360 340 340 350" fill="none" stroke="none"/>
  <path id="loop" d="M340 350 C300 260 120 170 20 160 C140 160 300 120 330 220 C350 320 340 520 380 700 C420 600 470 500 420 400 C390 350 360 340 340 350" fill="none" stroke="none"/>
  {lab("l-r", 870, 160, ["a paced ventricular beat", "conducts back to the", "atrium: a retrograde P"], (420, 420), "bad")}
  {lab("l-s", 870, 450, ["the pacer senses it as", "a new atrial beat, and", "paces again: an endless loop"], cls="bad")}
  {lab("l-f", 870, 680, ["fix: lengthen PVARP, so", "the atrial channel is not", "listening then"], cls="good")}
""")

save(95, "Pacemaker-mediated tachycardia", "95", [
 Q("The question. What causes pacemaker-mediated tachycardia?", "**Pacemaker-mediated tachycardia** is caused by?"),
 A("The answer is {reveal}B. {state}Sensing of retrograde atrial activation.", ["Pacer-induced atrial fibrillation", "Sensing retrograde atrial activation", "Inappropriate ventricular sensing", "Lead fracture"], 1,
   "**Retrograde atrial sensing**."),
 DIV,
 D("An endless loop",
   "{r}A dual chamber pacemaker paces the ventricle. That beat conducts backwards to the atrium, giving a retrograde P wave. {s}The pacemaker senses it as a new atrial beat, and paces the ventricle again, which conducts back again: an endless loop tachycardia. {f}It is prevented by lengthening the post-ventricular atrial refractory period, so the retrograde P wave falls while the atrial channel is not listening.",
   svg,
   [show("#gen", "r", dur=0.3), show("#la", at=0.2, dur=0.5), show("#lv", at=0.3, dur=0.5), flow("#ret", at=0.6, count=3, dur=1.2, color="#2D6CB0", r=9, note="Retrograde VA conduction."), show("#l-r", at=0.6),
    flow("#loop", "s", count=6, dur=2.4, color="#C0392B", r=9, note="Sensed, then paced again: endless loop."), show("#l-s", at=0.8),
    show("#l-f", "f", at=0.2, note="Prevention: a longer PVARP.")],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#gen", "#la", "#lv", "#l-r", "#l-s", "#l-f"]),
 WN("{a}It is not atrial fibrillation started by the pacer. {c}Nor inappropriate ventricular sensing. {d}Nor a broken lead, which causes failure to pace or sense.",
    [W("a", "Pacer-induced AF", "**Not** the mechanism."), W("c", "Ventricular oversensing", "**Not** the mechanism."), W("d", "Lead fracture", "Causes **failure**, not tachycardia.")]),
 R("Take home. {a}A retrograde P wave, taken for a real one. {answer}Sensing of retrograde atrial activation.",
   [("a", "PMT: **retrograde P** sensed")],
   "B · **Retrograde sensing**"),
])
