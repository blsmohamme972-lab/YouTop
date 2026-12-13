from sb import *
from atlas import *
from parts import ecg, badge

def beats(x0, y, xs, h=70):
    d = f"M{x0} {y}"; x = x0
    for nx in xs:
        d += f" L{nx} {y} l8 {-h * .2:.0f} l8 {h * .2:.0f} l10 0 l4 {h * .12:.0f} l6 {-h * 1.12:.0f} l6 {h * 1.2:.0f} l4 {-h * .2:.0f} l20 0 q14 {-h * .34:.0f} 28 0"
        x = nx + 94
    return d + f" L{x + 60} {y}"
svg = SVG("60 120 1200 760", f"""
  <path id="ss" d="{beats(80, 360, [120, 260, 400, 840, 980])}" fill="none" stroke="#25282D" stroke-width="5"/>
  <path id="ps" d="M520 300 L820 300" stroke="#C0392B" stroke-width="6" stroke-dasharray="14 10"/>
  <text id="tp" class="bad" x="670" y="280" text-anchor="middle">sinus arrest</text>
  <path id="pc" d="{beats(80, 640, [120, 260, 400, 540, 680, 820, 960])}" fill="none" stroke="#2F7D5B" stroke-width="5"/>
  {"".join(f'<path class="spk" d="M{x} 580 L{x} 660" stroke="#2D6CB0" stroke-width="4"/>' for x in (540, 680))}
  {badge("b-p", 980, 540, "paced", "#2D6CB0")}
""")

save(88, "The commonest reason for a pacemaker", "88", [
 Q("The question. What is the most common indication for permanent pacing?", "Commonest indication for **permanent pacing**?"),
 A("The answer is {reveal}D. {state}Sick sinus syndrome.", ["Complete heart block", "Second-degree AV block", "Chronic bifascicular block", "Sick sinus syndrome"], 3, "**Sick sinus syndrome**."),
 DIV,
 D("A sinus node that stalls",
   "{s}In sick sinus syndrome, the sinus node fires too slowly, stops for long pauses, or alternates between fast and slow rhythms. {p}A pacemaker fills the pauses. It is the most common reason for permanent pacing.",
   svg,
   [drw("#ss", "s", dur=2.0, note="Sinus bradycardia and arrest."), show("#ps", at=1.2, dur=0.4), show("#tp", at=1.4),
    drw("#pc", "p", dur=2.0, note="Pacing fills the pauses."), show(".spk", at=1.0, dur=0.3), show("#b-p", at=1.2, pop=True)],
   hidden=["#ss", "#ps", "#tp", "#pc", ".spk", "#b-p"]),
 P("The other indications",
   "{c}Complete heart block is the other major indication, and the most dangerous one if left untreated. {b}Second-degree block depends on its type and level. And chronic bifascicular block without symptoms seldom needs a pacemaker.",
   [I("c", "Complete heart block", "major, most dangerous", "bad"), I("b", "Second-degree, bifascicular", "depends; seldom if no symptoms", "")]),
 R("Take home. {a}A stalling sinus node is the commonest reason. {answer}Sick sinus syndrome.",
   [("a", "**Sick sinus**: most pacemakers")],
   "D · **Sick sinus syndrome**"),
])
