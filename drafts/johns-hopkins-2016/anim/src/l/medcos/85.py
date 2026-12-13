from sb import *
from atlas import *

DEP = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#8C7A8F" stroke="#4D3F50" stroke-width="3"/>' for x, y, r in ((560, 620, 16), (680, 720, 12), (470, 780, 14), (720, 560, 10)))
svg = SVG("-60 30 1420 900", ext() + f"""
  <g id="sa"><path d="M250 420 C220 460 230 530 280 560 C330 590 360 540 350 480 C340 430 290 400 250 420 Z" fill="#7B2D26" stroke="#3E1410" stroke-width="4"/></g>
  <g id="dep">{DEP}</g>
  {lab("l-s", 910, 160, ["primary malignant:", "mostly sarcomas, such", "as angiosarcoma"], (300, 490), "bad")}
  {lab("l-m", 910, 520, ["metastases are far more", "common, and usually", "silent"], (680, 720), "")}
""")

save(85, "Malignant tumours of the heart", "85", [
 Q("The question. Which statements about malignant cardiac tumours are true?", "**Malignant cardiac tumours**: which are true?"),
 A("The answers are {reveal}A and B. {state}Sarcomas are the commonest primary malignancy, and metastases are usually silent.",
   ["Sarcomas: most frequent primary malignancy", "Metastases usually asymptomatic", "Adjuvant therapy prolongs survival", "Renal tumour in the atrium: no resection", "Constriction: an indication to operate"], [0, 1],
   "**A** and **B**."),
 DIV,
 D("Primary and secondary",
   "{s}Most cardiac tumours are benign. Of the primary malignant ones, sarcomas are the most frequent, especially angiosarcoma, often in the right atrium. {m}Metastases to the heart are far more common than primary tumours, and most cause no symptoms at all.",
   svg,
   [show("#sa", "s", dur=0.8, note="Angiosarcoma: the commonest primary malignancy."), pulse("#sa", at=0.8, times=2, scale=1.06), show("#l-s", at=0.6),
    show("#dep", "m", dur=1.0, note="Metastases: common and usually silent."), show("#l-m", at=0.6)],
   hidden=["#sa", "#dep", "#l-s", "#l-m"]),
 WN("{c}Chemotherapy and irradiation have not clearly prolonged survival. {d}A kidney tumour growing into the atrium can still be removed, with bypass. {e}Constriction from malignancy is not in itself a reason to operate.",
    [W("c", "Adjuvant therapy helps", "**No clear** survival gain."), W("d", "Renal tumour: no resection", "**Resectable**, on bypass."), W("e", "Constriction: operate", "**Not** in itself.")]),
 R("Take home. {a}Sarcomas lead the primaries; metastases are common and quiet. {answer}A and B.",
   [("a", "**Sarcoma**; silent **metastases**")],
   "A, B"),
])
