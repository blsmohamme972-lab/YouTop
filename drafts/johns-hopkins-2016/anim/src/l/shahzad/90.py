from sb import *
from atlas import *

svg = SVG("-190 30 1120 960", heart() + f"""
  <g id="ring"><ellipse cx="655" cy="456" rx="58" ry="15" fill="none" stroke="#4E545B" stroke-width="10"/><ellipse cx="655" cy="456" rx="58" ry="15" fill="none" stroke="#CBD0D5" stroke-width="4"/></g>
  <g id="tear"><path d="M736 470 L752 486 L738 500 L756 516" fill="none" stroke="#7C1D1D" stroke-width="8" stroke-linecap="round"/></g>
  <path id="bl" d="M750 500 C800 560 820 700 800 860 C790 900 760 930 700 940" fill="none" stroke="none"/>
  <g id="drain"><rect x="640" y="900" width="120" height="70" rx="10" fill="#FBF9F4" stroke="#8F8A80" stroke-width="3"/><rect id="fill" x="646" y="960" width="108" height="4" fill="#9B2C22"/></g>
  {lab("l-m", -170, 110, ["A difficult mitral", "replacement, an", "elderly woman"], (655, 456), "", frm=(100, 200))}
  {lab("l-r", -170, 110, ["the classic setting for", "a tear of the ventricle", "at the AV groove"], (745, 490), "bad", frm=(100, 200))}
  {lab("l-b", -170, 110, ["100 ml an hour for", "6 hours: surgical", "until proved otherwise"], cls="bad")}
""")

save(90, "Bleeding after mitral valve replacement", "90", [
 Q("The question. After a difficult mitral valve replacement, an elderly woman bleeds 100 ml an hour for 6 hours. Her clotting tests are abnormal despite plasma and blood, and the echo windows are poor. What is the next step?",
   "After a **difficult MVR**: bleeding **100 ml/h for 6 h**, despite FFP. Next step?", facts=["Elderly woman", "Abnormal clotting; 4 FFP, 2 blood given", "Poor transthoracic windows"]),
 A("The correct answer is {reveal}A. {state}Return to the operating theatre.",
   ["Return to theatre", "Subxiphoid window", "Cryoprecipitate", "TOE", "Platelets"], 0,
   "Take her **back to theatre**."),
 DIV,
 D("Bleeding you cannot wait on",
   "{m}A difficult mitral replacement in an elderly woman {r}is the classic setting for a rupture of the left ventricle at the atrioventricular groove. {b}Bleeding that goes on at 100 ml an hour for six hours must be treated as surgical until proved otherwise.",
   svg,
   [show("#ring", "m", pop=True, note="Mitral valve replacement."), show("#l-m", at=0.3),
    show("#tear", "r", pop=True, note="Risk of LV rupture at the AV groove (elderly, small ventricle, difficult MVR)."), pulse("#tear", at=0.5, times=3), hide("#l-m", dur=0.2), show("#l-r", at=0.3),
    flow("#bl", "b", count=8, dur=1.6, color="#9B2C22", r=9, note="Persistent bleeding: assume a surgical cause."), to("#fill", at=0.5, attr={"y": 910, "height": 54}, dur=3.0), hide("#l-r", dur=0.2), show("#l-b", at=0.3)],
   hidden=["#ring", "#tear", "#l-m", "#l-r", "#l-b"]),
 WN("Why not the others? {c}More cryoprecipitate {e}or platelets is tempting, but she has had plasma and still bleeds. {d}A transoesophageal study {b}or a subxiphoid window only delays the treatment. The clotting can be corrected in theatre, while the bleeding point is found.",
    [W("c", "C · cryoprecipitate", "she **still bleeds** after plasma"), W("e", "E · platelets", "fix it **in theatre**"), W("d", "D · TOE", "only **delays**"), W("b", "B · subxiphoid window", "only **delays**")]),
 R("Take home. {a}Steady bleeding after a difficult mitral replacement is surgical until proved otherwise. {answer}Return to theatre.",
   [("a", "Think **AV groove rupture**")],
   "A · **Return to theatre**"),
])
