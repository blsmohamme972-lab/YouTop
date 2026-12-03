from sb import *

VEIN = 'fill="none" stroke="#8A4A55" stroke-width="50" stroke-linecap="round"'
ABL = 'fill="none" stroke="#4ADE80" stroke-width="7" stroke-dasharray="15 9" stroke-linecap="round"'
svg = SVG("30 70 840 700", f"""
  <!-- left atrium from behind -->
  <path d="M206 284 L104 238" {VEIN}/><path d="M206 478 L104 524" {VEIN}/><path d="M474 284 L576 238" {VEIN}/><path d="M474 478 L576 524" {VEIN}/>
  <path id="laa" d="M232 240 C204 184 262 156 300 190 C320 208 308 236 286 246 Z" fill="#5A2A33" stroke="#B8707A" stroke-width="5"/>
  <rect x="180" y="230" width="320" height="300" rx="86" fill="#3A1820" stroke="#B8707A" stroke-width="6"/>
  <rect id="box" x="196" y="246" width="288" height="268" rx="60" fill="rgba(74,222,128,.16)"/>
  <text class="mono" x="340" y="372" text-anchor="middle">LEFT ATRIUM</text>
  <text class="s" x="340" y="404" text-anchor="middle" style="font-size:23px">posterior wall</text>
  <path d="M236 592 C300 618 380 618 444 592" fill="none" stroke="#F1DFC0" stroke-width="9" stroke-linecap="round"/>
  <text class="s" x="340" y="644" text-anchor="middle" style="font-size:23px">mitral annulus</text>
  <ellipse class="pvi" cx="176" cy="381" rx="52" ry="150" {ABL}/><ellipse class="pvi" cx="504" cy="381" rx="52" ry="150" {ABL}/>
  <path class="bx" d="M196 244 L484 244" {ABL}/><path class="bx" d="M196 518 L484 518" {ABL}/>
  <path id="mi" d="M390 518 L390 604" {ABL}/>
  <path id="cut" d="M222 252 L296 236" fill="none" stroke="#4ADE80" stroke-width="8" stroke-linecap="round"/>
  <!-- right atrium -->
  <g id="ra"><path d="M720 250 L720 130 M720 520 L720 632" fill="none" stroke="#5B8DEF" stroke-width="44" stroke-linecap="round"/>
    <ellipse cx="720" cy="385" rx="104" ry="150" fill="#3A1820" stroke="#B8707A" stroke-width="6"/>
    <text class="mono" x="772" y="330" text-anchor="middle" style="font-size:20px">RIGHT</text><text class="mono" x="772" y="356" text-anchor="middle" style="font-size:20px">ATRIUM</text></g>
  <path class="ral" d="M720 150 L720 620" {ABL}/><path class="ral" d="M720 440 L800 480" {ABL}/>
  <!-- the meter -->
  <text class="mono" x="110" y="696">FREEDOM FROM AF</text>
  <rect class="panel" x="110" y="710" width="680" height="28" rx="14"/>
  <rect id="bar" x="110" y="710" width="40" height="28" rx="14" fill="#4ADE80"/>
  <g id="l-80"><text class="good" x="800" y="696" text-anchor="end">80% at 1 year, off drugs</text></g>
  <g id="l-pvi"><text class="good" x="334" y="206" style="font-size:28px">Vein isolation</text></g>
  <g id="l-box"><text class="good" x="334" y="206" style="font-size:28px">Box lesion</text></g>
""")

save(215, "Surgery for atrial fibrillation", "43.5", [
 Q("The question. Which statement is true of outcomes after surgery for atrial fibrillation?",
   "Which is **true** regarding **outcomes after surgery** for atrial fibrillation?"),
 A("The correct answer is {reveal}B: one-year freedom from atrial fibrillation after Cox-Maze 4, off antiarrhythmic medications, is 80 percent. {state}Eighty percent at one year, without drugs.",
   ["Long-term freedom from AF after Cox-Maze IV for lone AF is 80 percent",
    "One-year freedom from AF after Cox-Maze IV off antiarrhythmic medications is 80 percent",
    "A biatrial lesion set does not improve late freedom from AF",
    "Isolation of the entire posterior left atrium does not improve drug-free freedom from AF",
    "Freedom from AF after PVI for paroxysmal AF ranges between 65 and 80 percent"], 1,
   "One year after Cox-Maze IV, about **80%** are free of AF without antiarrhythmic drugs."),
 DIV,
 D("Building the lesion set",
   "{pvi}Isolating the pulmonary veins comes first. {box}Joining the rings isolates the whole posterior wall, the box lesion: better drug-free success. {mi}A mitral line and removal of the appendage complete the left side. {ra}Right atrial lines make it biatrial: better late freedom.",
   svg,
   [drw(".pvi", "pvi", dur=1.0, note="First, the pulmonary veins are isolated."), show("#l-pvi", at=0.4), to("#bar", attr={"width": 250}, dur=1.0, at=0.5),
    hide("#l-pvi", "box", dur=0.25), drw(".bx", dur=0.8, note="Box lesion: the whole posterior wall is isolated. Better drug-free success."),
    show("#box", at=0.6), show("#l-box", at=0.4), to("#bar", attr={"width": 380}, dur=1.0, at=0.6),
    drw("#mi", "mi", dur=0.6, note="A line to the mitral annulus, and the appendage is removed."), drw("#cut", dur=0.4, at=0.7), to("#laa", opacity=0.25, dur=0.5, at=0.9),
    to("#bar", attr={"width": 460}, dur=0.8, at=0.6),
    show("#ra", "ra", note="Right atrial lines make the set biatrial: better late freedom from AF."), drw(".ral", dur=0.9, at=0.5),
    to("#bar", attr={"width": 544}, dur=1.0, at=0.8), show("#l-80", at=1.5, pop=True)],
   hidden=["#box"]),
 WN("{a}Eighty percent is the one-year figure: later, it falls. {c}A biatrial set does improve late freedom, {d}and so does isolating the posterior wall.",
   [W("a", 0, "80% is the one-year figure: later it is lower"), W("c", 2, "A biatrial set does improve late freedom"),
    W("d", 3, "The box lesion does improve drug-free success")]),
 R("Take home. {a}A more complete lesion set gives more durable rhythm control. {answer}Cox-Maze 4: 80 percent free of fibrillation, off drugs, at one year.",
   [("a", "A more **complete lesion set** gives more durable sinus rhythm")],
   "B · Cox-Maze IV: **80%** free of AF, off drugs, at one year"),
])
