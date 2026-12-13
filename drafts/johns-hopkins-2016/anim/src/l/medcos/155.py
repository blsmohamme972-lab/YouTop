from sb import *
from atlas import *
from parts import af, vt
import random

def fib(x0, y, w, n=40, seed=4):
    r = random.Random(seed); a = w / n; d = f"M{x0} {y}"
    for _ in range(n): d += f" q{a / 2:.1f} {r.uniform(-24, 24):.0f} {a:.1f} 0"
    return d
svg = SVG("40 120 1300 740", f"""
  <g id="atr"><path d="{fib(320, 250, 600)}" fill="none" stroke="#7A5A12" stroke-width="4"/><text class="s" x="90" y="258">atria: AF</text></g>
  <g id="nod"><path d="{af(320, 470, 600, 5)}" fill="none" stroke="#2F7D5B" stroke-width="4"/><text class="s" x="90" y="478">via AV node</text></g>
  <g id="kp"><path d="{vt(320, 700, 600, 16)}" fill="none" stroke="#C0392B" stroke-width="5"/><text class="s" x="90" y="708">via pathway</text></g>
  {lab("l-n", 960, 450, ["the node filters:", "a safe rate"], cls="good")}
  {lab("l-k", 960, 680, ["short refractory period:", "almost every impulse", "gets through"], cls="bad")}
""")

save(155, "Why WPW can be dangerous", "155", [
 Q("The question. A twenty-seven-year-old surgical resident with supraventricular tachycardia has Wolff-Parkinson-White syndrome at EP study. Which statements are true?", "**WPW**: which are true?"),
 A("The answers are {reveal}B, D and E. {state}The danger is the pathway's short refractory period; in the book about half show VA block after division; and catheter and surgical ablation both do well.",
   ["Always a single bundle of Kent", "Danger: short refractory period", "Finding a pathway: always interrupt", "About half: VA block after division", "Catheter and surgery: excellent results"], [1, 3, 4], "**B, D, E**."),
 DIV,
 D("A gate without a filter",
   "{a}In atrial fibrillation, the atria fire hundreds of times a minute. {n}The AV node needs time to recover, so it lets only some through. {k}A pathway with a short refractory period recovers almost at once, so nearly every impulse reaches the ventricles, and the rate can approach fibrillation.",
   svg,
   [show("#atr", "a", dur=0.4), drw("#atr path", at=0.2, dur=1.6),
    show("#nod", "n", dur=0.4), drw("#nod path", at=0.2, dur=1.6, note="The AV node filters."), show("#l-n", at=1.2),
    show("#kp", "k", dur=0.4), drw("#kp path", at=0.2, dur=1.6, note="The pathway does not."), show("#l-k", at=1.2)],
   hidden=["#atr", "#nod", "#kp", "#l-n", "#l-k"]),
 P("After the pathway is divided",
   "{v}In the book, about half of patients show VA block after a successful division. {e}Radiofrequency catheter ablation and surgical division both give excellent results, with low morbidity.",
   [I("v", "About half", "VA block after division", "good"), I("e", "Catheter or surgery", "excellent, low morbidity", "good")]),
 WN("{a}There may be more than one accessory pathway. {c}And finding a pathway is not, by itself, a reason to cut it.",
    [W("a", "A single bundle of Kent", "There may be **several**."), W("c", "Found: always interrupt", "**Not** by itself.")]),
 R("Take home. {a}The pathway has no filter: that is the danger. {answer}B, D and E.",
   [("a", "WPW: **short refractory period** is the danger")],
   "B, D, E"),
])
