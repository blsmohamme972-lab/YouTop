from sb import *
from atlas import *
from parts import cor_tri

svg = SVG("-190 60 1100 900", cor_tri() + f"""
  <path id="f1" d="M854 326 L770 344 C720 350 680 370 662 408 L660 440 C650 480 630 520 620 580" fill="none" stroke="none"/>
  <path id="f2" d="M854 412 L776 404 C730 396 690 396 664 408 L660 440 C650 480 630 520 620 580" fill="none" stroke="none"/>
  {lab("l-c", -170, 150, ["Chronic symptoms:", "congested lungs,", "pulmonary", "hypertension"], cls="bad")}
  {lab("l-r", -170, 150, ["No reason to wait.", "On bypass, through", "the right atrium and", "the atrial septum"], cls="hl")}
  {lab("l-x", -170, 700, ["The membrane is", "cut away: relief", "is complete"], (660, 410), "good", frm=(60, 720))}
""")

save(381, "Cor triatriatum", "80.2", [
 Q("The question. Which is true regarding surgical management of subdivided atrium?",
   "Which is true regarding **surgical management of subdivided atrium**?"),
 A("The correct answer is {reveal}B. {state}Urgent repair is indicated in older patients with chronic symptoms.",
   ["50% of patients born with subdivided left atrium die in infancy untreated", "Urgent repair is indicated in older patients with chronic symptoms",
    "Hypothermic circulatory arrest is used in all patients with subdivided left atrium", "A left atrial approach is recommended for repair of subdivided left atrium in infants",
    "Percutaneous membrane disruption is preferred in subdivided right atrium"], 1,
   "Symptoms from the membrane: **repair without delay**."),
 DIV,
 D("Cut the membrane",
   "{c}An older patient with chronic symptoms has a membrane that obstructs the pulmonary veins. The lungs are congested, and the pulmonary pressure rises. {r}Once there are symptoms, there is no reason to wait. On bypass, the surgeon usually goes through the right atrium and the atrial septum. {x}The membrane is cut away, and the obstruction is relieved completely.",
   svg,
   [show("#l-c", "c", note="An obstructing membrane: pulmonary venous congestion and pulmonary hypertension."), pulse("#mem", at=0.4, times=3, scale=1.06), pulse("#pvs", at=1.6, times=2, scale=1.04),
    show("#way", "r", dur=0.8, note="Usual approach: right atrium and atrial septum, on bypass."), hide("#l-c", dur=0.2), show("#l-r", at=0.3),
    hide("#mem", "x", dur=0.6, note="Resection relieves the obstruction completely."), hide("#up", at=0.6, dur=1.0), hide("#way", dur=0.3),
    flow("#f1", at=0.8, count=5, dur=1.8, color="#C0392B", r=8), flow("#f2", at=1.0, count=5, dur=1.8, color="#C0392B", r=8), show("#l-x", at=0.6)],
   hidden=["#way", "#l-c", "#l-r", "#l-x"]),
 WN("Why not the others? {a}Without treatment, most infants with a tight opening die. {c}Circulatory arrest is not needed in every patient. {d}And the usual approach is through the right atrium.",
    [W("a", "A · 50% die in infancy", "**most** die untreated"), W("c", "C · arrest in all", "**not** needed in all"), W("d", "D · left atrial approach", "usually the **right atrium**")]),
 R("Take home. {a}Resection cures the obstruction. {answer}Urgent repair is indicated in older patients with chronic symptoms.",
   [("a", "Symptoms: **do not wait**")],
   "B · **Urgent repair** when symptomatic"),
])
