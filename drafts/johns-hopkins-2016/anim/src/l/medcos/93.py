from sb import *
from atlas import *
from h4 import h4
from pace import gen, lead, LEAD_V, LEAD_A

svg = SVG("-200 30 1480 900", h4() + gen() + lead("lv", LEAD_V) + lead("la", LEAD_A) + f"""
  <path id="sa" d="M300 300 C380 320 430 380 470 440" fill="none" stroke="none"/>
  <circle id="sn" cx="300" cy="290" r="16" fill="#F2CB5C" stroke="#7A5A12" stroke-width="3"/>
  {lab("l-s", 870, 160, ["the sinus node still", "works: the pacer senses", "each atrial beat"], (300, 290), "good")}
  {lab("l-v", 870, 560, ["then paces the ventricle", "in step: AV synchrony,", "a rate that follows"], (380, 700), "good")}
""")

save(93, "Pacing with a working sinus node", "93", [
 Q("The question. What is the most common pacing mode for symptomatic bradycardia with an underlying sinus rhythm?", "Symptomatic bradycardia, **sinus rhythm present**: commonest mode?"),
 A("The answer is {reveal}C. {state}DDD.", ["AAI", "DVI", "DDD", "VVI"], 2, "**DDD**."),
 DIV,
 D("Two chambers, in step",
   "{s}When there is an underlying sinus rhythm, a dual chamber pacemaker senses each atrial beat. {v}It then paces the ventricle in step, keeping atrioventricular synchrony and a rate that follows the sinus node. DDD paces both chambers, senses both, and both triggers and inhibits.",
   svg,
   [show("#gen", "s", dur=0.3), show("#la", at=0.2, dur=0.6), show("#lv", at=0.4, dur=0.6), show("#sn", at=0.6, pop=True), flow("#sa", at=0.8, count=3, dur=1.0, color="#E3A33B", r=9, note="Atrial beats sensed."), show("#l-s", at=0.6),
    pulse("#lv", "v", times=3, scale=1.02, note="Ventricle paced in synchrony: DDD."), show("#l-v", at=0.4)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#gen", "#la", "#lv", "#sn", "#l-s", "#l-v"]),
 TB("Which mode for whom",
   "{a}AAI: isolated sinus node disease, with normal AV conduction. {v}VVI: chronic atrial fibrillation. {d}DDD: bradycardia with an underlying sinus rhythm, the commonest.",
   ["Mode", "Patient"],
   [ROW(["AAI", "Sinus node disease, AV conduction intact"], "a"), ROW(["VVI", "Chronic atrial fibrillation"], "v"), ROW(["DDD", "Sinus rhythm present: the commonest"], "d", hi=True)]),
 R("Take home. {a}Keep the atria and ventricles in step. {answer}DDD.",
   [("a", "Sinus rhythm present: **DDD**")],
   "C · **DDD**"),
])
