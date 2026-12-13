from sb import *
from atlas import *
from parts import axes

FL = "M180 620 L280 620 C300 690 340 700 380 690 C420 680 440 640 460 600 C500 380 560 340 640 360 C720 380 780 460 820 540 L880 620 C900 690 940 700 980 690"
svg = SVG("60 100 1220 800", axes(160, 760, 1060, 200, "one beat", "left coronary flow") + f"""
  <rect id="sys" x="280" y="200" width="180" height="560" fill="#C0392B" fill-opacity=".08"/><text id="tsy" class="s" x="370" y="230" text-anchor="middle">systole</text>
  <path id="fl" d="{FL}" fill="none" stroke="#C0392B" stroke-width="7" stroke-linecap="round"/>
  <text id="tdi" class="good" x="640" y="320" text-anchor="middle">most flow in diastole</text>
  <g id="g1">{gauge("ex", 1120, 240, 80, 420, "#2D6CB0", "O2 extraction", 0.75)}</g>
  {lab("l-e", 760, 820, ["extraction is already near", "maximal at rest: more need", "means more flow"], cls="")}
""")

save(132, "How the coronary flow is regulated", "132", [
 Q("The question. Which statements about the physiology of the coronary circulation are true?", "**Coronary physiology**: which are true?"),
 A("The answers are {reveal}C and D. {state}Adenosine is the chief metabolic regulator, and sympathetic stimulation constricts the coronaries.",
   ["Extraction can rise with demand", "Flow is maximal in systole", "Adenosine: chief metabolic regulator", "Sympathetic stimulation constricts"], [2, 3], "**C** and **D**."),
 DIV,
 D("Flow, not extraction",
   "{s}In systole the contracting muscle squeezes its own vessels, so left coronary flow is greatest in diastole. {e}And the heart already extracts most of the oxygen from its blood at rest. So when demand rises, it needs more flow, not more extraction.",
   svg,
   [show("#sys", "s", dur=0.4), show("#tsy", at=0.2), drw("#fl", at=0.4, dur=2.0, note="Left coronary flow peaks in diastole."), show("#tdi", at=1.6),
    show("#g1", "e", dur=0.4, note="Extraction near maximal at rest."), show("#l-e", at=0.6)],
   hidden=["#sys", "#tsy", "#fl", "#tdi", "#g1", "#l-e"]),
 P("Who sets the flow",
   "{a}When demand outstrips supply, the muscle releases adenosine, which dilates the coronaries: the most important metabolic regulator. {n}Sympathetic stimulation, through alpha receptors, constricts them, even when the output must rise.",
   [I("a", "Adenosine", "dilates: chief metabolic regulator", "good"), I("n", "Sympathetic, alpha", "constricts the coronaries", "bad")]),
 R("Take home. {a}Adenosine opens, alpha tone closes, diastole fills. {answer}C and D.",
   [("a", "**Adenosine**; flow in **diastole**")],
   "C, D"),
])
