from sb import *
from atlas import *

svg = SVG("-60 30 1360 900", ext() + tube("M600 860 C590 720 600 580 630 480 C680 420 760 420 820 470", 16, "ven", "gcv", cap="round") + f"""
  <g id="ga">{gauge("ga", 960, 200, 90, 420, "#C0392B", "artery", 1.0)}</g>
  <g id="gs">{gauge("gs", 1120, 200, 90, 420, "#2D6CB0", "coronary sinus", 1.0)}</g>
  <text id="ta" x="1005" y="180" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#C0392B">100%</text>
  <text id="ts" x="1165" y="180" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#2D6CB0">35%</text>
  {lab("l-v", 820, 760, ["the cardiac veins", "drain to the", "coronary sinus"], (610, 760), "")}
""")

save(49, "Coronary sinus saturation", "49", [
 Q("The question. If blood entering the coronary arteries is one hundred percent saturated, what is the saturation in the coronary sinus?", "Coronary arterial blood **100%**: coronary sinus saturation?"),
 A("The answer is {reveal}D. {state}About thirty-five percent.", ["75%", "60%", "50%", "35%", "Less than 20%"], 3, "About **35%**."),
 DIV,
 D("The heart takes most of it",
   "{a}Blood enters the coronary arteries fully saturated. {e}Even at rest, the heart extracts sixty-five to seventy-five percent of the oxygen. {s}So the blood returning to the coronary sinus is only about thirty-five percent saturated.",
   svg,
   [show("#ga", "a", pop=True), show("#ta", at=0.3, pop=True),
    show("#gcv", "e", dur=0.8, note="High resting oxygen extraction: 65-75%."), show("#l-v", at=0.6),
    show("#gs", "s", pop=True), to("#gsf", at=0.3, attr=gset(200, 420, 0.35), dur=1.4, note="Coronary sinus: about 35% saturated."), show("#ts", at=1.4, pop=True)],
   hidden=["#gcv", "#ga", "#gs", "#ta", "#ts", "#l-v"]),
 NUM("Nothing left to take",
   "{n}The heart takes sixty-five to seventy-five percent of the oxygen at rest, one of the highest extractions in the body. Because extraction is already almost maximal, the heart can meet a higher demand only by increasing its blood flow.",
   "n", "65–75", "%", None, "of the oxygen, taken at rest", "more demand needs more flow"),
 R("Take home. {a}The heart wrings out its blood. {answer}About thirty-five percent.",
   [("a", "Extraction near **maximal**")],
   "D · **35%**"),
])
