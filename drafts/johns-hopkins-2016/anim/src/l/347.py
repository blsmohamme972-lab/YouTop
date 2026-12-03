from sb import *
from atlas import *

BACK = (tube("M868 414 L756 452 M870 496 L756 480", 28, "art", "lvn") + cut(868, 414, 28, -8) + cut(870, 496, 28, 2)
        + tube("M140 428 L266 452 M138 506 L266 480", 28, "art", "rvn") + cut(140, 428, 28, 6) + cut(138, 506, 28, 0)
        + '<g id="dv">' + tube("M540 470 L540 990", 32, "art") + '</g>'
        + tube("M262 466 C400 452 620 452 762 466", 58, "art", "conf", cap="round"))
FRONT = '<g id="vv">' + tube("M770 462 C836 440 850 300 838 200 C826 124 700 100 338 112", 34, "art") + '</g>'
BODY = ext(cor=False, veins=False, back=BACK, front=FRONT) + """
  <path id="fu" fill="none" stroke="none" d="M262 466 C400 452 620 452 762 466 C836 440 850 300 838 200 C826 124 700 100 338 112 C300 120 300 200 300 420"/>
  <path id="fd" fill="none" stroke="none" d="M762 466 C640 452 560 452 540 480 L540 912"/>
  <g id="dia"><path d="M-110 950 C150 912 380 930 540 940 C700 930 900 912 1090 950" fill="none" stroke="#A9574A" stroke-width="16" stroke-linecap="round"/><path d="M-110 950 C150 912 380 930 540 940 C700 930 900 912 1090 950" fill="none" stroke="#E7A193" stroke-width="9" stroke-linecap="round"/></g>
  <path id="pin" d="M492 922 L524 940 L492 958 Z M588 922 L556 940 L588 958 Z" fill="#E8472A"/>
  <g id="l-c"><path class="lead" d="M400 458 L110 690"/><circle class="dot" cx="110" cy="690" r="5"/><text class="s" x="-96" y="730">the four veins join</text><text class="s" x="-96" y="762">behind the heart</text></g>
  <g id="l-v"><path class="lead" d="M858 300 L920 250"/><circle class="dot" cx="920" cy="250" r="5"/><text class="s" x="890" y="200">vertical vein</text><text class="s" x="890" y="232">to innominate</text></g>
  <g id="l-u"><text class="good big" x="-96" y="150">Unobstructed</text><text class="s" x="-96" y="190">a large shunt,</text><text class="s" x="-96" y="222">mild cyanosis:</text><text class="s" x="-96" y="254">presents late</text></g>
  <g id="l-d"><path class="lead" d="M600 940 L700 880"/><circle class="dot" cx="700" cy="880" r="5"/><text class="s" x="716" y="870">squeezed below</text><text class="s" x="716" y="902">the diaphragm</text></g>
  <g id="l-o"><text class="bad big" x="-96" y="150">Obstructed</text><text class="s" x="-96" y="190">first hours of life:</text><text class="s" x="-96" y="222">deep cyanosis,</text><text class="s" x="-96" y="254">flooded lungs</text></g>
"""
svg = SVG("-110 30 1200 990", BODY)
GHOST = "#vent, #raa, #laa, #ra, #pa, #gl"

save(347, "Total anomalous pulmonary venous connection", "73.2", [
 Q("The question. Which is correct regarding the clinical presentation and diagnosis of total anomalous pulmonary venous connection?",
   "Which is correct regarding **presentation and diagnosis of TAPVC**?"),
 A("The correct answer is {reveal}B. {state}If the drainage is unobstructed, presentation may be delayed.",
   ["Severe congestive heart failure is common and is not associated with cyanosis", "If the TAPVC is unobstructed, presentation may be delayed",
    "A large coronary sinus is usually present in the supracardiac form", "Subdiaphragmatic drainage is a common finding in unobstructed TAPVC",
    "Echo typically shows small right-sided structures and large left-sided structures"], 1,
   "**Unobstructed** drainage: presentation may be **delayed**."),
 DIV,
 D("Veins that missed the left atrium",
   "{c}Behind the heart, the four pulmonary veins join a confluence that never reached the left atrium. {v}In the supracardiac form, a vertical vein carries it up to the innominate vein, and back to the right heart. {u}The path is wide open: a large shunt, mild cyanosis, and a baby who presents weeks later.",
   svg,
   [to(GHOST, "c", opacity=0.16, dur=0.9, note="The pulmonary veins join a confluence behind the heart, not the left atrium."), show("#l-c", at=0.6),
    show("#vv", "v", dur=0.9, note="Supracardiac: a vertical vein to the innominate vein and the superior vena cava."), show("#l-v", at=0.6),
    flow("#fu", "v", at=0.8, until="u", count=7, dur=3.2, color="#E8472A", r=8),
    hide("#l-c", "u", dur=0.3), show("#l-u", note="Unobstructed: large left-to-right shunt, mild cyanosis, late presentation."), flow("#fu", count=7, dur=3.2, color="#E8472A", r=8)],
   hidden=["#vv", "#dv", "#dia", "#pin", "#l-c", "#l-v", "#l-u", "#l-d", "#l-o"]),
 D("The pinched path",
   "{d}In the infracardiac form, the vein runs down through the diaphragm, to the portal system. {o}There it is squeezed, and the lungs flood within hours: deep cyanosis, and a surgical emergency.",
   svg,
   [to(GHOST, "d", opacity=0.16, dur=0.5), flow("#fd", at=0.5, until="o", count=5, dur=2.4, color="#E8472A", r=8, note="Infracardiac: a descending vein through the diaphragm to the portal system."),
    show("#pin", "o", pop=True, note="Obstructed: severe cyanosis and pulmonary oedema in the first hours."), pulse("#pin", at=0.5), show("#l-d", at=0.3),
    to("#lvn .body, #rvn .body, #conf .body", at=0.8, stroke="#8E3A5E", dur=1.2), show("#l-o", at=1.0)],
   hidden=["#vv", "#pin", "#l-c", "#l-v", "#l-u", "#l-d", "#l-o"]),
 WN("{a}Heart failure here always comes with some cyanosis. {c}A large coronary sinus marks the cardiac form. {e}And the echo shows a large right heart, with small left chambers.",
    [W("a", 0, "Complete mixing: **always some cyanosis**"), W("c", 2, "Large coronary sinus: the **cardiac** form"), W("e", 4, "Echo: **large right** heart, small left")]),
 R("Take home. {a}A free path gives a big shunt and little cyanosis. {answer}If the drainage is unobstructed, presentation may be delayed.",
   [("a", "Obstructed, often **infracardiac**: an emergency at birth")],
   "B · **Unobstructed: delayed presentation**"),
])
