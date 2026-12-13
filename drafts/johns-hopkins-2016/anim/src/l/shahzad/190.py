from sb import *
from atlas import *
from parts import badge

X = lambda p: 650 + p * 5
svg = SVG("120 60 1120 900", tube("M400 900 L400 580", 56, "art") + tube("M400 584 C380 500 362 400 362 120", 44, "art", "ica") + tube("M404 584 C440 500 470 400 480 120", 32, "art", "eca") + f"""
  <path id="pl" d="M366 566 C376 526 378 486 368 446 C390 476 394 526 388 566 Z" fill="#F2D97E" stroke="#7A6520" stroke-width="4"/>
  <text class="s" x="340" y="110" text-anchor="end">internal</text><text class="s" x="500" y="110">external</text>
  <g id="scale"><rect x="{X(0)}" y="400" width="500" height="44" rx="22" fill="#EDE6D6" stroke="#A8935F" stroke-width="3"/>
    <rect x="{X(80)}" y="400" width="{X(100) - X(80)}" height="44" rx="22" fill="#C0392B" opacity=".75"/>
    <text class="s" x="{X(0)}" y="480">0%</text><text class="s" x="{X(100)}" y="480" text-anchor="end">100%</text>
    <text x="{X(90)}" y="380" text-anchor="middle" style="font-size:28px;font-weight:700;fill:#C0392B">repair ≥ 80%</text></g>
  <g id="mk"><path d="M{X(50)} 390 L{X(50)} 456" stroke="#25282D" stroke-width="8"/><text x="{X(50)}" y="520" text-anchor="middle" style="font-size:34px;font-weight:700;fill:#25282D">50%</text></g>
  {badge("b-c", 650, 640, "proceed with CABG", "#2F7D5B")}
  {badge("b-d", 650, 720, "then serial Duplex scans", "#2D6CB0")}
  {lab("l-s", 650, 180, ["right internal carotid:", "50% narrowed, no", "neurological symptoms"], (360, 500), "hl", frm=(644, 174))}
""")

save(190, "Carotid stenosis before CABG", "190", [
 Q("The question. Before elective bypass surgery, a sixty-nine year old man has a right carotid bruit and no neurological symptoms. Duplex shows a fifty percent internal carotid stenosis. What is the best plan?",
   "Before **CABG**: asymptomatic **50%** right ICA stenosis. Best plan?", facts=["69-year-old man", "Right carotid bruit", "No neurological symptoms"]),
 A("The correct answer is {reveal}C. {state}Proceed with the coronary surgery, and follow the carotid with serial Duplex scans.",
   ["Cancel CABG; carotid angiogram", "Carotid repair first, CABG later", "CABG, then serial Duplex", "Combined CABG and carotid repair", "Staged CABG and carotid repair"], 2,
   "**CABG**, then **follow with Duplex**."),
 DIV,
 D("Moderate, and silent",
   "{s}The right internal carotid is fifty percent narrowed, and he has no symptoms. {t}For an asymptomatic stenosis, the guidelines quoted by the book advise repair only from eighty percent. {p}So nothing should hold up his bypass. Proceed, and follow the carotid with serial Duplex scans.",
   svg,
   [show("#pl", "s", dur=0.8, note="Moderate (50%) asymptomatic ICA stenosis."), show("#l-s", at=0.4),
    show("#scale", "t", dur=0.6, note="Asymptomatic: CEA from 80% (ACC/AHA, as quoted)."), show("#mk", at=0.8, pop=True),
    show("#b-c", "p", pop=True, note="Proceed with CABG; serial Duplex follow-up."), show("#b-d", at=0.6, pop=True)],
   hidden=["#pl", "#scale", "#mk", "#b-c", "#b-d", "#l-s"]),
 WN("{a}Cancelling for an angiogram, {b}repairing the carotid first, {d}or combining {e}or staging the two operations belong to severe disease, not to a silent fifty percent.",
    [W("a", "Cancel, angiogram", "Not needed at **50%**."), W("b", "Carotid first", "Repair is for **≥ 80%** if asymptomatic."), W("d", "Combined or staged", "For **severe** disease.")]),
 R("Take home. {a}A silent fifty percent stenosis does not hold up bypass surgery. {answer}Proceed, and follow it with Duplex.",
   [("a", "Asymptomatic **50%**: watch it")],
   "C · **CABG**, then **serial Duplex**"),
])
