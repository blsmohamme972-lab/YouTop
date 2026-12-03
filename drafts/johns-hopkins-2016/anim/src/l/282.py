from sb import *
from atlas import *

deps = "".join(f'<circle class="dep" cx="{x}" cy="{y}" r="9" fill="#FBF9F4" stroke="#5F6DB8" stroke-width="3"/>' for x, y in ((610, 500), (668, 540), (716, 496), (770, 548), (816, 506), (640, 590), (742, 596), (800, 600)))
svg = SVG("40 60 860 860", f"""
  {DEFS}
  {tube("M60 150 L880 150", 40, "art")}{tube("M710 170 L710 420", 22, "art")}
  {kidney()}
  <path id="kf" class="neutral" style="opacity:.82" d="M290 200 C400 196 448 290 410 372 C392 410 392 450 410 488 C448 570 400 664 290 660 C186 660 130 560 130 430 C130 300 186 200 290 200 Z"/>
  {skin()}{deps}
  <path id="fa" fill="none" stroke="none" d="M70 150 L520 150 C520 300 470 392 400 426 C440 470 450 560 446 790"/>
  <path id="fb" fill="none" stroke="none" d="M70 150 L710 150 L710 440"/>
  <text class="mono" x="70" y="104">GADOLINIUM IN THE BLOOD</text>
  <text class="s" x="710" y="770" text-anchor="middle">skin</text>
  <text id="l-u" class="good" x="290" y="740" text-anchor="middle">out in the urine</text>
  <g id="l-k"><text class="bad" x="250" y="716" text-anchor="middle">eGFR under 30,</text><text class="bad" x="250" y="756" text-anchor="middle">AKI, dialysis</text></g>
  <g id="l-s"><text class="bad big" x="470" y="850" text-anchor="middle">Skin hard as wood, joints stiff</text></g>
""")

save(282, "Cardiac MRI", "57.2", [
 Q("The question. Patients having gadolinium enhanced M R I are at risk of nephrogenic systemic fibrosis if they have what?",
   "Patients undergoing gadolinium enhanced MRI are at risk of **NSF** if they have:"),
 A("The correct answer is {reveal}D: renal failure. {state}Gadolinium leaves the body only through the kidneys.",
   ["Liver failure", "Heart failure", "Pancreatic insufficiency", "Renal failure", "Prior CVA"], 3,
   "**Renal failure** puts a patient at risk of nephrogenic systemic fibrosis."),
 DIV,
 D("One way out",
   "{g}Gadolinium is cleared by the kidneys. Within hours, it is in the urine. {f}When the kidneys fail, that door is shut. The contrast stays in the body for a long time. {s}It settles in the skin, the joints and the organs, and sets off fibrosis: thick bundles of collagen.",
   svg,
   [flow("#fa", "g", until="f", count=6, dur=2.6, color="#FBF9F4", r=9, note="Normal kidneys: gadolinium is excreted within hours."), show("#l-u", at=1.4),
    hide("#l-u", "f", dur=0.3), show("#kf", dur=0.8, note="Renal failure: gadolinium is retained."), to("#kid", at=0.2, scale=0.9, transformOrigin="50% 50%", dur=0.8), to("#kf", at=0.2, scale=0.9, transformOrigin="50% 50%", dur=0.8), show("#l-k", at=0.8),
    flow("#fb", at=1.0, until="s", count=5, dur=2.2, color="#FBF9F4", r=9),
    show(".dep", "s", stagger=0.12, pop=True, note="It deposits in tissue and triggers fibrosis."), show(".fib2", at=1.0, stagger=0.2), to("#derm", at=1.0, fill="#DDB09A", dur=1.2), show("#l-s", at=1.8)],
   hidden=["#kf", ".fib2"]),
 P("Before the contrast",
   "{a}Check renal function before giving gadolinium. {b}With severe kidney disease, avoid it, or use a safer agent at the lowest dose. {c}The disease can disable, and can kill.",
   [I("a", "**Check the eGFR** first"), I("b", "Severe disease: **avoid**, or lowest dose of a safer agent", icon="alert"), I("c", "Fibrosis of skin, joints and organs: **can be fatal**", tone="bad")]),
 R("Take home. {a}No kidneys, no way out for gadolinium. {answer}The risk factor is renal failure.",
   [("a", "Gadolinium leaves **only by the kidneys**")],
   "D · **Renal failure**"),
])
