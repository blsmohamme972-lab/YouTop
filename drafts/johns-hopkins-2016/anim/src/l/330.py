from sb import *
from atlas import *

roof = vol("M512 352 C580 332 690 342 720 402 C730 452 700 482 650 482 L522 482 C502 442 502 392 512 352 Z", "atr", "laroof")
cols = artery("M588 424 C596 384 616 352 638 324", 13, "art", "u1") + artery("M612 432 C650 402 690 362 706 318", 13, "art", "u2") + artery("M636 430 C702 420 752 372 772 326", 13, "art", "u3")
cond = tube("M580 520 C560 440 580 370 640 322", 44, "graft", "cond", cap="round") + '<path id="rings" d="M556 470 L600 462 M558 436 L602 432 M566 402 L608 404 M580 372 L620 380 M600 346 L636 360" stroke="#8F8A80" stroke-width="2.5" fill="none" opacity=".8"/>'
svg = SVG("-110 30 1030 900", f"""
  {ext("pavsd", pa=22, front=roof + cols + '<g id="cg">' + cond + '</g>')}
  <path id="fc" fill="none" stroke="none" d="M560 640 C560 520 566 400 640 322 L860 336"/><path id="fc2" fill="none" stroke="none" d="M560 640 C560 520 566 400 640 322 L170 330"/>
  <g id="l-u"><path class="lead" d="M770 330 L880 180"/><circle class="dot" cx="880" cy="180" r="5"/><text class="s" x="800" y="130">collaterals</text><text class="s" x="800" y="162">joined</text></g>
  <g id="l-c"><path class="lead" d="M556 430 L60 250"/><circle class="dot" cx="60" cy="250" r="5"/><text class="s" x="48" y="226" text-anchor="end">conduit from the</text><text class="s" x="48" y="258" text-anchor="end">right ventricle</text></g>
  <g id="l-o"><text class="good big" x="-96" y="850">One stage</text><text class="s" x="-96" y="888">unifocalized, conduit,</text><text class="s" x="-96" y="920">septal defect closed</text></g>
""")

save(330, "Pulmonary atresia with VSD and MAPCAs", "69.5", [
 Q("The question. Which is true for outcomes after surgical repair of pulmonary atresia with V S D and collaterals?",
   "Which is true for **outcomes** after surgical repair of PA-VSD with MAPCAs?"),
 A("The correct answer is {reveal}B. {state}About seventy five percent of patients can have complete unifocalization at the first operation.",
   ["Early mortality is 50 percent in patients requiring creation of an aortopulmonary window", "About 75 percent of patients can undergo complete unifocalization at the initial operation",
    "Intracardiac repair is achieved in less than 30 percent", "Overall operative mortality is 10 to 15 percent", "Surgical reintervention for PA reconstruction is required in less than 10 percent"], 1,
   "About **75 percent**: complete unifocalization at the initial operation."),
 DIV,
 D("Everything in one operation",
   "{u}In experienced centres, through one sternotomy, all the collaterals are brought together. {c}A conduit joins the right ventricle to the new pulmonary arteries, {v}and the septal defect is closed.",
   svg,
   [show("#u1, #u2, #u3", "u", stagger=0.4, note="All collaterals unifocalized to the central pulmonary arteries."), show("#l-u", at=0.8),
    show("#cg", "c", dur=0.8, note="A conduit from the right ventricle to the pulmonary arteries."), show("#l-c", at=0.4), flow("#fc", at=0.9, until="v", count=4, dur=1.8, color="#AEBBEC", r=8), flow("#fc2", at=1.1, until="v", count=4, dur=1.8, color="#AEBBEC", r=8),
    show("#l-o", "v", note="The VSD is closed in the same stage."), flow("#fc", at=0.2, count=4, dur=1.8, color="#AEBBEC", r=8)],
   hidden=["#u1", "#u2", "#u3", "#cg", "#l-u", "#l-c", "#l-o"]),
 NUM("At the first operation", "{n}About three patients in four can have it all done at the initial operation.", "n", 75, unit="%",
     caption="complete unifocalization at the initial operation", sub="the others are staged: a shunt or an aortopulmonary window first"),
 WN("{a}Mortality with an aortopulmonary window is nowhere near fifty percent. {c}Intracardiac repair is reached in most patients, not a minority. {d}Operative mortality is low. {e}And later work on the rebuilt pulmonary arteries is not rare.",
    [W("a", 0, "Staging is **not** that dangerous"), W("c", 2, "Complete repair in **most** patients"), W("d", 3, "Operative mortality is **low**"), W("e", 4, "PA reintervention is **not rare**")]),
 R("Take home. {a}Most are finished in one stage. {answer}About seventy five percent have complete unifocalization at the initial operation.",
   [("a", "One sternotomy: unifocalize, conduit, **close the VSD**")],
   "B · **About 75 percent in one stage**"),
])
