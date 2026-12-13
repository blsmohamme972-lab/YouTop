from sb import *
from atlas import *
from parts import plaque, brain_small, clamp

svg = SVG("-130 -210 1090 1140", brain_small() + ext() + plaque("q1", 446, 310, 13) + plaque("q2", 474, 214, 13) + plaque("q3", 566, 152, 13) + clamp() + f"""
  <path id="fe" d="M450 290 C470 170 500 150 490 110 L480 66 C478 20 540 -40 560 -100" fill="none" stroke="none"/>
  <g id="g1">{tube("M700 110 C770 300 730 520 668 640", 12, "art", cap="round")}</g>
  <g id="vv"><ellipse cx="470" cy="470" rx="40" ry="16" fill="none" stroke="#2F7D5B" stroke-width="8"/></g>
  {lab("l-a", -112, 60, ["debris in the", "ascending aorta", "and the arch"], (446, 310), "bad", frm=(60, 140))}
  {lab("l-c", -112, 60, ["valve + bypass:", "more handling,", "longer bypass, an", "opened heart"], cls="hl")}
  {lab("l-e", 760, -130, ["emboli reach", "the brain"], (640, -120), "bad", frm=(756, -124))}
""")

save(84, "Stroke after cardiac surgery", "84", [
 Q("The question. Neurological injury after heart surgery affects 3 to 9% of patients. Which operation has the highest incidence of stroke?",
   "Which operation carries the **highest stroke risk**?"),
 A("The correct answer is {reveal}A. {state}Combined valve and coronary bypass surgery.",
   ["Combined valve and CABG", "Isolated valve", "Isolated CABG", "Double valve", "MIDCAB"], 0,
   "**Valve plus CABG** carries the most."),
 DIV,
 D("Where the strokes come from",
   "{a}The main source of stroke is atherosclerotic debris from the ascending aorta and the arch. {c}A combined valve and bypass operation does the most to it: more handling, a longer bypass, and an opened heart. {e}So it carries the highest risk of stroke. Despite recent innovations, the incidence has not fallen.",
   svg,
   [show("#q1, #q2, #q3", "a", pop=True, stagger=0.25, note="Atherosclerotic debris in the ascending aorta and arch: the main source."), show("#l-a", at=0.3),
    show("#clamp", "c", pop=True, note="Combined procedures: more aortic manipulation, longer bypass, open chambers."), show("#vv", at=0.5, pop=True), drw("#g1 path", at=0.8, dur=1.0), hide("#l-a", dur=0.2), show("#l-c", at=0.3),
    flow("#fe", "e", count=5, dur=2.0, color="#25282D", r=7, note="Embolic stroke: 3-9% have neurological injury."), show("#emb .em", at=1.0, stagger=0.3), show("#l-e", at=1.2)],
   hidden=["#q1", "#q2", "#q3", "#clamp", "#vv", "#emb .em", "#l-a", "#l-c", "#l-e"]),
 P("Two ways the brain is hurt",
   "{a}Most injuries come from emboli, {b}the rest from poor perfusion of the brain. {c}And the more an operation adds to the aorta and the time on bypass, the higher the risk.",
   [I("a", "**Emboli**: debris and air", tone="bad", icon="alert"), I("b", "**Low brain perfusion**"), I("c", "Combined operations: **highest** risk")]),
 R("Take home. {a}Do the most to a diseased aorta, and the brain pays. {answer}Combined valve and bypass surgery has the highest stroke rate.",
   [("a", "Stroke source: **aortic debris**")],
   "A · **Combined valve and CABG**"),
])
