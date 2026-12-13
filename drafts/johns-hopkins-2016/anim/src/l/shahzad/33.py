from sb import *
from atlas import *
from parts import ecg, badge

svg = SVG("-60 20 1220 1100", ext() + f"""
  <path id="vag" d="M-20 90 C60 200 200 300 318 396 M250 340 C320 420 380 500 430 556" fill="none" stroke="#C3952E" stroke-width="12" stroke-linecap="round"/>
  <path id="vag2" d="M-20 90 C60 200 200 300 318 396" fill="none" stroke="none"/><path id="vag3" d="M-20 90 C60 200 180 290 250 340 C320 420 380 500 430 556" fill="none" stroke="none"/>
  <circle id="sa" cx="318" cy="396" r="16" fill="#E6B94F" stroke="#9A7420" stroke-width="4"/><circle id="av" cx="430" cy="556" r="16" fill="#E6B94F" stroke="#9A7420" stroke-width="4"/>
  <g id="blk"><circle cx="190" cy="270" r="46" fill="none" stroke="#C0392B" stroke-width="8"/><path d="M158 238 L222 302" stroke="#C0392B" stroke-width="8"/></g>
  <path id="slow" d="{ecg(0, 1000, 940, 3, 70)}" fill="none" stroke="#25282D" stroke-width="5" stroke-linejoin="round"/>
  <path id="fast" d="{ecg(0, 1000, 940, 6, 70)}" fill="none" stroke="#C0392B" stroke-width="5" stroke-linejoin="round"/>
  {lab("l-v", 900, 560, ["The vagus slows", "the sinus and", "AV nodes"], cls="", lh=34)}
  {lab("l-d", 900, 560, ["Disopyramide", "blocks it: the", "heart speeds up"], cls="bad", lh=34)}
  {lab("l-r", -40, 1086, ["strongest: disopyramide > quinidine > procainamide"], cls="hl")}
""")

save(33, "Antiarrhythmic drugs", "33", [
 Q("The question. Which class one antiarrhythmic is most likely to cause tachycardia, dry mouth, urinary retention, blurred vision and constipation?",
   "Which class I drug most likely causes **tachycardia, dry mouth, urinary retention, blurred vision, constipation**?"),
 A("The correct answer is {reveal}E. {state}Disopyramide.",
   ["Lidocaine", "Flecainide", "Propafenone", "Mexiletine", "Disopyramide"], 4,
   "**Disopyramide**: the most anticholinergic."),
 DIV,
 D("Cutting the brake",
   "{v}The vagus nerve acts as a brake on the sinus and A V nodes, through acetylcholine. {d}Class one A drugs also block that action. Without the brake, the sinus rate and A V conduction rise, so the heart speeds up. {r}The strongest blocker is disopyramide, then quinidine, then procainamide.",
   svg,
   [drw("#vag", "v", dur=1.4, note="Vagal tone slows the SA and AV nodes."), flow("#vag2", at=0.8, until="d", count=4, dur=1.6, color="#9A7420", r=8), flow("#vag3", at=1.0, until="d", count=4, dur=1.8, color="#9A7420", r=8),
    drw("#slow", at=0.6, dur=2.0, ease="none"), show("#l-v", at=0.3),
    show("#blk", "d", pop=True, note="Anticholinergic action of class IA drugs: faster SA rate and AV conduction."), hide("#slow", at=0.6, dur=0.4), drw("#fast", at=0.8, dur=2.0, ease="none"), hide("#l-v", dur=0.2), show("#l-d", at=0.4), pulse("#sa, #av", at=0.8, times=3, scale=1.4),
    show("#l-r", "r", note="Anticholinergic strength: disopyramide > quinidine > procainamide.")],
   hidden=["#vag", "#blk", "#slow", "#fast", "#l-v", "#l-d", "#l-r"]),
 P("The same block, everywhere",
   "{a}The same anticholinergic action, elsewhere in the body, gives the rest: {b}a dry mouth, {c}urinary retention, {d}blurred vision, {e}and constipation.",
   [I("a", "**Tachycardia**: the heart"), I("b", "**Dry mouth**"), I("c", "**Urinary retention**"), I("d", "**Blurred vision**"), I("e", "**Constipation**")]),
 R("Take home. {a}Class one A drugs are also anticholinergic. {answer}Disopyramide is the most likely to cause these effects.",
   [("a", "Class IA: **anticholinergic** too")],
   "E · **Disopyramide**"),
])
