from sb import *
from atlas import *
from parts import axes, badge

FP = "M160 420 C220 420 240 200 300 200 C360 200 380 330 440 340 C500 350 520 260 580 270 C640 280 680 380 760 400"
ECGG = " ".join(f"M{160 + k * 60} 760 L{180 + k * 60} 760 L{186 + k * 60} 720 L{192 + k * 60} 790 L{198 + k * 60} 760 L{220 + k * 60} 760" for k in range(16))
svg = SVG("60 80 1180 860", axes(140, 440, 820, 160, "seconds", "counts") + f"""
  <path id="fp" d="{FP}" fill="none" stroke="#C0392B" stroke-width="7" stroke-linecap="round"/>
  <text class="s" x="180" y="150">first pass: one bolus, one passage</text>
  <path id="ec" d="{ECGG}" fill="none" stroke="#25282D" stroke-width="4"/>
  <text class="s" x="160" y="660">gated equilibrium: hundreds of beats added up</text>
  {badge("b-f", 860, 260, "a few seconds", "#2F7D5B")}
  {badge("b-g", 860, 720, "≥ 10 × longer", "#C0392B")}
""")

save(59, "First-pass versus gated scans", "59", [
 Q("The question. Comparing gated equilibrium and first-pass radionuclide studies of the left ventricle, which statement is correct?", "**Gated equilibrium** vs **first pass**: which is correct?"),
 A("The answer is {reveal}B. {state}A gated equilibrium study takes at least ten times as long.",
   ["Gated is more accurate for EF", "Gated imaging time is at least 10 times longer", "Both use the same tracers", "Both need a bolus"], 1, "**At least 10 × longer**."),
 DIV,
 D("Seconds or minutes",
   "{f}A first-pass study follows a single bolus on its first passage through the heart, in a few seconds. {g}A gated equilibrium study waits until the tracer is mixed in the blood, then adds up hundreds of beats. Its imaging time is at least ten times longer.",
   svg,
   [drw("#fp", "f", dur=1.6, note="First pass: a single bolus, a few seconds."), show("#b-f", at=1.2, pop=True),
    drw("#ec", "g", dur=2.4, note="Gated equilibrium (MUGA): hundreds of beats summed."), show("#b-g", at=2.0, pop=True)],
   hidden=["#fp", "#ec", "#b-f", "#b-g"]),
 WN("{a}They give similar ejection fractions. {c}They can use different tracers. {d}Only the first-pass study needs a bolus.",
    [W("a", "Gated more accurate", "**Similar** ejection fractions."), W("c", "Same tracers", "Can **differ**."), W("d", "Both need a bolus", "Only **first pass**.")]),
 R("Take home. {a}One passage in seconds, or hundreds of beats in minutes. {answer}Gated imaging takes at least ten times as long.",
   [("a", "Gated: **≥ 10 ×** the imaging time")],
   "B · **≥ 10 × longer**"),
])
