from sb import *
from atlas import *
import math

LV_S = "M676 462 C696 540 686 640 644 726 C620 778 590 820 566 832 C552 790 548 700 552 610 C553 550 556 500 562 462 Z"
MVA = "M592 448 C600 490 612 524 634 552 C628 520 618 486 608 448 Z"
SAM = "M592 448 C590 480 574 506 552 524 C572 500 594 478 608 448 Z"
OUT = "M630 720 C610 620 580 520 552 456 C476 410 430 350 432 296 C438 196 520 136 612 160"
GY, GH = 560, 260
dial = ('<path d="M-130 420 A100 100 0 0 1 70 420" fill="none" stroke="#8F8A80" stroke-width="10" stroke-linecap="round"/>'
        '<g id="needle"><path d="M-30 420 L-30 334" stroke="#25282D" stroke-width="8" stroke-linecap="round"/></g><circle cx="-30" cy="420" r="13" fill="#25282D"/>'
        '<text class="s" x="-30" y="470" text-anchor="middle">blood pressure</text>')
svg = SVG("-170 40 1100 920", heart() + f"""
  <path id="fo" d="{OUT}" fill="none" stroke="none"/>
  {dial}{gauge("gv", -80, GY, 100, GH, "#7F92D6", "CVP", 0.6)}
  {lab("l-n", -150, 130, ["Outflow open,", "ventricle full"], cls="good")}
  {lab("l-u", -150, 130, ["Underfilled:", "it obstructs again"], cls="bad")}
  {lab("l-v", -150, 130, ["Give volume"], cls="good big")}
  <g id="iv"><rect x="800" y="90" width="90" height="130" rx="22" fill="#DCE8F4" stroke="#7F92D6" stroke-width="4"/><path d="M845 220 L845 300" stroke="#7F92D6" stroke-width="7"/><text class="s" x="845" y="76" text-anchor="middle">volume</text></g>
""")
N = dict(svgOrigin="-30 420")
save(127, "After septal myectomy", "26.2", [
 Q("The question. After a septal myectomy for hypertrophic obstructive cardiomyopathy, a young man's blood pressure is very labile, with a central venous pressure of 3. What should be done to stabilize him?",
   "After **septal myectomy** for HOCM: very **labile** pressure in the first hour.",
   ask="What should be done to stabilize him?",
   facts=["24 years old", "Systolic 70 to 180", "CVP 9, now 3", "Sinus rhythm 90, LBBB"]),
 A("The correct answer is {reveal}D. {state}Volume resuscitation.",
   ["Initiation of nitroprusside as an afterload reducing agent", "DDD pace at 100 bpm", "Add beta-blocker to minimize stress on the aortic suture line", "Volume resuscitation", "Add milrinone at 0.3 mcg/kg/min"], 3,
   "A labile pressure with a low CVP: **give volume**."),
 DIV,
 D("A thick ventricle must stay full",
   "{n}After myectomy, the outflow tract is open, as long as the ventricle is well filled. {u}Here the filling pressure has fallen. The thick, small cavity empties too far, the mitral leaflet is drawn towards the septum, and the outflow obstructs again. {v}The answer is volume. The cavity fills, the leaflet moves away, and the pressure steadies.",
   svg,
   [flow("#fo", "n", until="u", count=6, dur=1.8, color="#E8472A", r=9, note="A full ventricle keeps its outflow tract open."), show("#l-n"),
    to("#gvf", "u", attr=gset(GY, GH, 0.15), dur=1.2, note="Low filling: the small cavity obstructs its own outflow, and the pressure becomes labile."), hide("#l-n", dur=0.2), show("#l-u", at=0.3),
    to("#lv", at=0.6, attr={"d": LV_S}, dur=1.2), to("#mva", at=0.9, attr={"d": SAM}, dur=0.9), flow("#fo", at=1.0, until="v", count=2, dur=2.6, color="#E8472A", r=6),
    to("#needle", at=1.2, rotation=-55, **N, dur=0.5), to("#needle", at=1.7, rotation=60, **N, dur=0.45, repeat=11, yoyo=True, ease="sine.inOut"),
    show("#iv", "v", pop=True, note="Volume resuscitation: the cavity fills and the obstruction is relieved."), hide("#l-u", dur=0.2), show("#l-v", at=0.3), to("#gvf", at=0.5, attr=gset(GY, GH, 0.7), dur=1.4),
    to("#lv", at=0.8, attr={"d": LVP}, dur=1.4), to("#mva", at=0.8, attr={"d": MVA}, dur=1.0), to("#needle", at=0.6, rotation=0, **N, dur=1.0), flow("#fo", at=1.4, count=6, dur=1.8, color="#E8472A", r=9)],
   hidden=["#l-n", "#l-u", "#l-v", "#iv"]),
 WN("{a}Nitroprusside lowers afterload, and deepens the obstruction. {b}Pacing faster shortens filling. {c}There is no aortic suture line to protect here. {e}Milrinone, an inotrope and vasodilator, worsens the obstruction.",
    [W("a", 0, "Less afterload: **more obstruction**"), W("b", 1, "Faster rate: **less filling**"), W("c", 2, "Not the problem here"), W("e", 4, "Inotrope: **more obstruction**")]),
 R("Take home. {a}A hypertrophied ventricle depends on its preload, before and after myectomy. {answer}Volume resuscitation.",
   [("a", "Avoid **vasodilators** and **inotropes**")],
   "D · **Volume resuscitation**"),
])
