from sb import *
from atlas import *
from parts import plaque, brain_small, badge

svg = SVG("-130 -210 1090 1140", brain_small() + ext() + plaque("q1", 420, 300, 14) + plaque("q2", 430, 220, 14) + plaque("q3", 470, 160, 13) + f"""
  <g id="can">{tube("M120 40 C220 80 320 170 410 236", 16, "gold", cap="round")}</g>
  <path id="fe" d="M420 236 C460 170 500 150 490 110 L480 66 C478 20 540 -40 560 -100" fill="none" stroke="none"/>
  <g id="probe"><rect x="250" y="150" width="70" height="120" rx="20" fill="#4E545B"/><path d="M320 180 L470 130 L470 320 L320 240 Z" fill="#7FB3D5" opacity=".35"/></g>
  <g id="alt"><circle cx="-40" cy="120" r="16" fill="#2F7D5B"/><text class="s" x="-14" y="128">axillary</text><circle cx="-40" cy="840" r="16" fill="#2F7D5B"/><text class="s" x="-14" y="848">femoral</text></g>
  {lab("l-p", -112, 380, ["plaques lie on the", "front of the", "ascending aorta"], (420, 300), "bad", frm=(150, 400))}
  {lab("l-c", -112, 380, ["the cannula breaks", "them loose"], cls="bad")}
  {lab("l-s", -112, 380, ["epiaortic scanning", "finds them; touch", "is not enough"], cls="good")}
  {lab("l-e", 760, -130, ["emboli reach", "the brain"], (640, -120), "bad", frm=(756, -124))}
""")

save(85, "Stroke and aortic cannulation", "85", [
 Q("The question. When is the risk of stroke highest during cardiopulmonary bypass?",
   "When is the **stroke risk highest** during bypass?"),
 A("The correct answer is {reveal}A. {state}When the aorta is cannulated.",
   ["Aortic cannulation", "Proximal anastomosis on a side-biting clamp", "Manipulating the left ventricle for distal anastomoses", "Placing the retrograde cannula", "Axillary artery cannulation"], 0,
   "At **aortic cannulation**."),
 DIV,
 D("The cannula and the plaque",
   "{p}Most atherosclerotic plaques lie on the front of the ascending aorta, and they cause most of the strokes. {c}Cannulating the aorta can break them loose, {e}and they go straight to the brain. {s}A pale, tethered aorta suggests disease, but touch is not sensitive enough. The best way to find plaques is epiaortic scanning.",
   svg,
   [show("#q1, #q2, #q3", "p", pop=True, stagger=0.25, note="Plaques mostly on the anterior ascending aorta."), show("#l-p", at=0.3),
    drw("#can path", "c", dur=1.0, note="Aortic cannulation: the highest-risk moment."), hide("#l-p", dur=0.2), show("#l-c", at=0.3),
    flow("#fe", "e", count=5, dur=2.0, color="#25282D", r=7, note="Embolisation of atheroma to the brain."), show("#emb .em", at=1.0, stagger=0.3), show("#l-e", at=1.2),
    hide("#can", "s", dur=0.4), show("#probe", at=0.3, dur=0.6, note="Epiaortic ultrasound: more sensitive than palpation."), hide("#l-c", dur=0.2), show("#l-s", at=0.3)],
   hidden=["#probe", "#alt", "#emb .em", "#l-p", "#l-c", "#l-s", "#l-e"]),
 P("When the aorta is diseased",
   "{a}Cannulate somewhere else: the axillary, femoral, subclavian or innominate artery, or the arch. {b}If there is no safe site, operate on a fibrillating heart, with hypothermia and a left ventricular vent. {c}Such an aorta should never be cross-clamped.",
   [I("a", "Another site: **axillary, femoral**, subclavian, innominate", icon="check"), I("b", "Fibrillating heart, **hypothermia**, LV vent"), I("c", "**Never** cross-clamp it", tone="bad", icon="alert")]),
 R("Take home. {a}The plaque on the front of the aorta is the danger. {answer}The risk is highest at aortic cannulation.",
   [("a", "Scan the aorta **before** you cannulate")],
   "A · **Aortic cannulation**"),
])
