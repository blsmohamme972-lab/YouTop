from sb import *
from atlas import *

svg = SVG("-60 30 1420 900", ext() + f"""
  <g id="lm">{tube("M612 446 C630 462 642 478 648 494", 16, "ven", cap="round")}</g>
  <path id="steal" d="M628 872 C676 722 672 582 648 494 C640 474 626 458 612 446 C620 400 636 360 652 318" fill="none" stroke="none"/>
  <path id="isch" d="M560 600 C620 560 720 600 730 700 C736 800 660 860 600 840 C560 800 540 680 560 600 Z" fill="#8C7A8F" opacity=".0"/>
  {lab("l-o", 910, 180, ["the left coronary", "arises from the", "pulmonary artery"], (620, 452), "bad")}
  {lab("l-s", 910, 420, ["after birth, lung", "pressure falls: blood", "steals back into it"], cls="bad")}
  {lab("l-i", 910, 660, ["ischaemia, infarction,", "heart failure in the", "first months"], (680, 720), "bad")}
""")

save(68, "The deadly coronary anomaly", "68", [
 Q("The question. Which congenital coronary lesion is most likely to cause death in infancy?", "Coronary anomaly most likely **fatal in infancy**?"),
 A("The answer is {reveal}B. {state}Origin of the left coronary artery from the pulmonary artery.",
   ["Coronary artery fistula", "Left coronary from the pulmonary artery", "Right coronary from the pulmonary artery", "Congenital coronary aneurysm"], 1,
   "**Left coronary from the PA** (ALCAPA)."),
 DIV,
 D("The left heart starves",
   "{o}Here the left coronary artery arises from the pulmonary artery, so the left ventricle gets blue blood at low pressure. {s}After birth, lung pressure falls, and blood even steals backwards from the left coronary system into the pulmonary artery. {i}Infants develop ischaemia, infarction and heart failure in the first months, and most die in the first year without an operation.",
   svg,
   [show("#lm", "o", dur=0.6, note="ALCAPA: the left coronary from the pulmonary artery."), pulse("#lm", at=0.6, times=2, scale=1.08), show("#l-o", at=0.4),
    flow("#steal", "s", count=7, dur=2.0, color="#2D6CB0", r=8, note="Coronary steal into the low-pressure pulmonary artery."), show("#l-s", at=0.8),
    to("#isch", "i", attr={"opacity": 0.55}, dur=1.2, note="Infarction and failure in early infancy."), show("#l-i", at=0.6)],
   hidden=["#lm", "#l-o", "#l-s", "#l-i"]),
 P("The repair",
   "{r}The left coronary is taken off the pulmonary artery, and reimplanted into the aorta. {t}The heart then has two coronary arteries fed at aortic pressure, and the ventricle can recover.",
   [I("r", "Reimplant into the aorta", "with a button of pulmonary wall", "good"), I("t", "A two-coronary system", "the ventricle can recover", "good")]),
 R("Take home. {a}Blue blood at low pressure, then steal. {answer}The left coronary from the pulmonary artery.",
   [("a", "**ALCAPA**: steal, infarction, failure")],
   "B · **ALCAPA**"),
])
