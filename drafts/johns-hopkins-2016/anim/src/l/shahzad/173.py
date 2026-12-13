from sb import *
from atlas import *

VERT = "".join(f'<rect x="830" y="{y}" width="70" height="56" rx="12" fill="#EDE6D6" stroke="#A8935F" stroke-width="4"/>' for y in range(420, 900, 70))
svg = SVG("-60 20 1120 940", VERT + coarct() + f"""
  <text class="mono" x="865" y="405" text-anchor="middle">SPINE</text>
  <g id="arr"><path d="M330 330 C260 300 200 300 150 330" fill="none" stroke="#C0392B" stroke-width="10" stroke-linecap="round"/><path d="M168 300 L130 342 L186 350 Z" fill="#C0392B"/></g>
  <g id="pin"><circle cx="800" cy="700" r="14" fill="#4E545B"/><circle cx="800" cy="800" r="14" fill="#4E545B"/></g>
  <ellipse id="hem" cx="720" cy="490" rx="130" ry="110" fill="#7C3A30" opacity=".35"/>
  <path id="tear" d="M690 480 L720 470 L705 495 L735 490" fill="none" stroke="#25282D" stroke-width="8" stroke-linecap="round"/>
  <g id="sg"><rect x="694" y="400" width="88" height="220" rx="16" fill="#B8C2CC" opacity=".8" stroke="#4E545B" stroke-width="4"/>{"".join(f'<path d="M698 {y} L778 {y + 20} M778 {y} L698 {y + 20}" stroke="#4E545B" stroke-width="3"/>' for y in range(410, 600, 30))}</g>
  {lab("l-d", -40, 120, ["head-on at speed: the", "mobile arch swings", "forward; the descending", "aorta is held to the spine"], cls="bad")}
  {lab("l-t", -40, 120, ["it tears where they meet:", "the isthmus, just past the", "left subclavian, by the", "ligamentum arteriosum"], (705, 485), "bad", frm=(380, 150))}
  {lab("l-h", -40, 120, ["the mediastinum holds", "the blood for a while;", "CT with contrast finds it"], cls="hl")}
  {lab("l-g", -40, 120, ["low blood pressure", "until repair; a stent", "graft, mostly"], cls="good")}
""")

save(173, "Blunt aortic injury", "173", [
 Q("The question. A belted driver hits a tree head-on at about forty-five miles an hour. She is shocked, alert, with sharp chest pain going through to her back. What is the most likely injury?",
   "Head-on crash, shocked, **chest pain to the back**. Most likely injury?", facts=["45 mph into a tree, belted", "BP 70 systolic, pulse 104", "GCS 15, pain radiating to back"]),
 A("The correct answer is {reveal}A. {state}Aortic transection.",
   ["Aortic transection", "Left pulmonary artery transection", "Diaphragmatic hernia", "Oesophageal rupture", "Splenic rupture"], 0,
   "**Aortic transection**."),
 DIV,
 D("Where the aorta tears",
   "{d}A head-on crash is a sudden deceleration. The mobile arch swings forward, while the descending aorta is held against the spine. {t}The shear tears the aorta where the two meet: the isthmus, by the ligamentum arteriosum. {h}The mediastinum holds the bleeding for a while. A plain film is unreliable; contrast CT is the test. {g}The pressure is kept low until repair, now mostly with a stent graft.",
   svg,
   [hide("#co", dur=0.01), show("#arr", "d", dur=0.5, note="Deceleration: the arch moves, the descending aorta is fixed."), show("#pin", at=0.6, pop=True), show("#l-d", at=0.3),
    show("#tear", "t", pop=True, note="Transection at the isthmus, by the ligamentum arteriosum."), hide("#arr", dur=0.3), hide("#l-d", dur=0.2), show("#l-t", at=0.3),
    show("#hem", "h", opacity=0.35, dur=1.2, note="Contained mediastinal haematoma; CT angiography to diagnose."), hide("#l-t", dur=0.2), show("#l-h", at=0.3),
    show("#sg", "g", dur=1.0, note="Permissive hypotension; endovascular stent graft."), to("#hem", at=0.8, opacity=0.12, dur=1.0), hide("#l-h", dur=0.2), show("#l-g", at=0.3)],
   hidden=["#arr", "#pin", "#hem", "#tear", "#sg", "#l-d", "#l-t", "#l-h", "#l-g"]),
 WN("{c}A torn diaphragm also follows a high-speed impact, but it puts abdominal contents in the chest, and does not send pain to the back. {e}A torn pulmonary artery, oesophagus or spleen fits this story far less well.",
    [W("c", "Diaphragmatic hernia", "Bowel in the chest; **no back pain**."), W("e", "PA, oesophagus, spleen", "Fit the deceleration story **far less**.")]),
 R("Take home. {a}Deceleration, shock, pain to the back: look at the isthmus. {answer}Aortic transection.",
   [("a", "Tear at the **isthmus**; CT; stent graft")],
   "A · **Aortic transection**"),
])
