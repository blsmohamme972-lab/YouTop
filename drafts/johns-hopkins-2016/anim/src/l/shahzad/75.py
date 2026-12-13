from sb import *
from atlas import *

CONF = tube("M150 470 L880 470", 34, "art", "conf", cap="round")
svg = SVG("-200 -20 1160 1240", ext(veins=False, back=CONF) + f"""
  <g id="inf">{tube("M560 880 L560 1060", 24, "art", cap="round")}</g>
  <g id="liv"><path d="M300 1040 C420 1000 760 1000 900 1060 C880 1160 700 1200 520 1190 C380 1180 300 1120 300 1040 Z" fill="#A9614F" stroke="#633228" stroke-width="4"/><text x="600" y="1130" text-anchor="middle" style="font-size:30px;font-weight:600;fill:#F8F0DC">liver: portal vein</text></g>
  {tube("M120 1180 C220 1150 300 1110 360 1080", 30, "mix", "umb")}
  <path id="dia" d="M180 950 C400 920 700 920 920 950" fill="none" stroke="#767D86" stroke-width="5" stroke-dasharray="12 10"/>
  <text class="mono" x="700" y="984">DIAPHRAGM</text>
  <path id="fi" d="M700 470 C620 600 570 800 560 1060 C520 1080 420 1090 360 1080" fill="none" stroke="none"/>
  {lab("l-c", -185, 300, ["The lung veins join", "behind the heart"], cls="")}
  {lab("l-i", -185, 300, ["and drain below the", "diaphragm, to the", "portal vein"], cls="hl")}
  {lab("l-u", -185, 980, ["umbilical vein: red", "blood from the lungs", "raises its oxygen"], (220, 1150), "bad", frm=(60, 1060))}
""")

save(75, "Total anomalous pulmonary venous connection", "75", [
 Q("The question. A one-day-old baby with a heart defect has a raised umbilical vein oxygen. What do you suspect?",
   "A newborn with heart disease and a **high umbilical vein O₂**. Suspect"),
 A("The correct answer is {reveal}D. {state}Extracardiac anomalous pulmonary venous return.",
   ["Transposition of the great arteries", "Umbilical vein to left hepatic artery fistula", "Intracardiac shunt (ASD/VSD)", "Extracardiac anomalous venous return", "Hyperventilation with oxygen"], 3,
   "**Infracardiac TAPVR** brings lung blood below."),
 DIV,
 D("Red blood in the wrong vein",
   "{c}In total anomalous pulmonary venous return, the veins from the lungs join behind the heart, and miss the left atrium. {i}In the type below the diaphragm, the common vein runs down through it, into the portal vein. {u}So oxygenated blood from the lungs reaches the veins of the liver and the umbilical vein, and its oxygen is raised. This type obstructs most often.",
   svg,
   [show("#conf", "c", dur=0.6, note="TAPVR: a common pulmonary venous confluence behind the heart."), show("#l-c", at=0.3),
    show("#inf", "i", dur=0.6, note="Infracardiac type (10-15%): a vertical vein through the diaphragm to the portal system."), flow("#fi", at=0.4, count=5, dur=2.4, color="#C0392B", r=9), hide("#l-c", dur=0.2), show("#l-i", at=0.3),
    to("#umb path", "u", stroke="#C0392B", dur=1.2, note="Oxygenated pulmonary venous blood raises umbilical vein saturation."), show("#l-u", at=0.4)],
   hidden=["#inf", "#l-c", "#l-i", "#l-u"]),
 P("When it obstructs",
   "{a}This type has the highest tendency to obstruct. {b}The baby is breathless and blue; the X-ray shows pulmonary oedema with a normal-sized heart. {c}It needs surgery.",
   [I("a", "Infracardiac: most often **obstructed**", tone="bad", icon="alert"), I("b", "Tachypnoea, cyanosis; **oedema**, normal heart size"), I("c", "**Surgical** correction")]),
 R("Take home. {a}Lung blood draining into the portal system. {answer}Suspect extracardiac anomalous venous return.",
   [("a", "High umbilical O₂: **infracardiac TAPVR**")],
   "D · **Extracardiac anomalous venous return**"),
])
