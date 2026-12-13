from sb import *
from atlas import *

svg = SVG("100 30 1200 940", heart("dorv") + f"""
  <path id="fa" d="M640 640 C580 600 530 560 500 530 C470 500 440 470 428 420 C430 340 470 220 560 160" fill="none" stroke="none"/>
  <path id="dc" d="M500 520 C480 460 470 420 450 380 M500 520 C530 460 550 400 560 330" fill="none" stroke="#2F7D5B" stroke-width="6" stroke-dasharray="10 8"/>
  {lab("l-b", 900, 220, ["both great arteries", "arise mostly from the", "right ventricle"], (440, 420), "")}
  {lab("l-v", 900, 480, ["the VSD is the left", "ventricle's only outlet:", "it rarely closes"], (500, 528), "bad")}
  {lab("l-d", 900, 740, ["doubly committed: the", "VSD lies under both", "great arteries"], (505, 470), "good")}
""")

save(115, "Double-outlet right ventricle", "115", [
 Q("The question. A one-year-old thought to have tetralogy turns out to have double-outlet right ventricle. Which statements are true?", "**DORV**, not tetralogy: which are true?"),
 A("The answers are {reveal}A and E. {state}The VSD rarely closes, and doubly committed describes its relation to the great arteries.",
   ["Spontaneous VSD closure is rare", "VSD site barely affects cyanosis", "Double-outlet LV does not occur", "DORV with AS is incompatible with life", "Doubly committed: relation to the great arteries"], [0, 4], "**A** and **E**."),
 DIV,
 D("The only way out",
   "{b}In double-outlet right ventricle, both great arteries arise mostly from the right ventricle. {v}The ventricular septal defect is the left ventricle's only outlet, so it rarely closes by itself. {d}A doubly committed defect is named for its relation to the great arteries: it lies beneath both of them.",
   svg,
   [pulse("#ao", "b", times=2, scale=1.02), show("#l-b", at=0.4, note="DORV: both arteries from the RV."),
    flow("#fa", "v", count=6, dur=1.6, color="#C0392B", r=9, note="The VSD: the LV's only exit."), show("#l-v", at=0.6),
    drw("#dc", "d", dur=1.0, note="Doubly committed: beneath both arteries."), show("#l-d", at=0.6)],
   hidden=["#dc", "#l-b", "#l-v", "#l-d"]),
 WN("{b}Where the defect lies strongly affects cyanosis. {c}Double-outlet left ventricle does exist. {d}And DORV with aortic stenosis is compatible with life.",
    [W("b", "Site barely matters", "It **strongly** affects cyanosis."), W("c", "No double-outlet LV", "It **exists**."), W("d", "Incompatible with life", "**Compatible**.")]),
 R("Take home. {a}The VSD is the exit, so it stays open. {answer}A and E.",
   [("a", "DORV: VSD **rarely closes**")],
   "A, E"),
])
