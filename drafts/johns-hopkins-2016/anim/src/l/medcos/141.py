from sb import *
from atlas import *

def stb(x0, y, n, dep=0):
    d = f"M{x0} {y}"
    for k in range(n):
        x = x0 + k * 140
        d += f" L{x + 30} {y} q8 -12 16 0 L{x + 60} {y} l4 8 l8 -70 l8 {70 + dep} L{x + 110} {y + dep} q12 -14 24 0 L{x + 140} {y}"
    return d
svg = SVG("60 100 1180 800", f"""
  <text class="s" x="120" y="200">rest</text><path id="r" d="{stb(120, 300, 6)}" fill="none" stroke="#25282D" stroke-width="4"/>
  <text class="s" x="120" y="460">exercise</text><path id="e" d="{stb(120, 560, 6, 14)}" fill="none" stroke="#C3952E" stroke-width="5"/>
  <text id="tb" class="hl" x="1000" y="520">borderline</text>
  <g id="ang"><rect x="420" y="660" width="420" height="80" rx="40" fill="#2D6CB0"/><text x="630" y="712" text-anchor="middle" style="fill:#FBF9F4;font-size:30px;font-weight:700">coronary arteriography</text></g>
""")

save(141, "Who needs coronary arteriography", "141", [
 Q("The question. A fifty-two-year-old woman with chest pain is considered for coronary arteriography. Which statement is true?", "**Coronary arteriography**: which is true?"),
 A("The answer is {reveal}B. {state}An atypical patient with a borderline positive stress test should have arteriography.",
   ["Every typical angina: arteriography", "Atypical, borderline stress test: arteriography", "Valve patients need none", "Transplant candidates need it"], 1, "**B**."),
 DIV,
 D("Settle the doubt",
   "{r}Arteriography is chosen by what it will change. {e}When the symptoms are atypical and the stress test is only borderline positive, the doubt remains. {a}Arteriography settles whether coronary disease is there.",
   svg,
   [drw("#r", "r", dur=1.2, note="Rest ECG."),
    drw("#e", "e", dur=1.4, note="Borderline ST depression on exercise."), show("#tb", at=1.2),
    show("#ang", "a", pop=True, note="Arteriography settles it.")],
   hidden=["#r", "#e", "#tb", "#ang"]),
 WN("{a}Not every patient with typical angina needs it; many do well on medicines. {c}Adults having valve surgery usually do have arteriography first. {d}In the book, refractory failure awaiting a transplant is not by itself an indication.",
    [W("a", "All typical angina", "**Not** all."), W("c", "Valve patients: none", "They usually **do**."), W("d", "Transplant candidates", "**Not** by itself.")]),
 R("Take home. {a}When the tests leave doubt, look at the arteries. {answer}B.",
   [("a", "Borderline test: **arteriography**")],
   "B · **Arteriography**"),
])
