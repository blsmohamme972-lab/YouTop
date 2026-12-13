from sb import *
from atlas import *
from h4 import h4

svg = SVG("-200 30 1480 900", h4() + f"""
  <path id="fv" d="M330 380 C330 300 330 200 330 60" fill="none" stroke="none"/>
  <path id="fp" d="M660 360 C760 340 860 320 960 300" fill="none" stroke="none"/>
  <g id="mvt"><path d="M540 470 L780 470" stroke="#7A6520" stroke-width="16" stroke-linecap="round" stroke-dasharray="80 30"/></g>
  <path id="nv" d="M690 30 C690 140 720 210 800 230 C880 250 900 160 860 120" fill="none" stroke="#E3B23C" stroke-width="7" stroke-linecap="round"/>
  {lab("l-t", 130, 120, ["tricuspid disease: back", "pressure in the veins:", "liver, ascites, anasarca"], (330, 160), "good", anchor="end")}
  {lab("l-o", 980, 420, ["pulmonary oedema:", "left-sided disease"], (900, 320), "bad")}
  {lab("l-h", 980, 120, ["hoarseness: a large left", "atrium presses the", "recurrent laryngeal nerve"], (840, 220), "bad")}
""")

save(74, "Symptoms of the right valve", "74", [
 Q("The question. Which are generally not symptoms of tricuspid valve disease?", "**Not** symptoms of **tricuspid** disease?"),
 A("The answers are {reveal}A and D. {state}Pulmonary oedema and hoarseness.", ["Pulmonary oedema", "Hepatic failure", "Anasarca", "Hoarseness"], [0, 3],
   "**Pulmonary oedema** and **hoarseness**."),
 DIV,
 D("Which side backs up",
   "{t}Tricuspid disease raises the pressure in the systemic veins. Its symptoms are venous congestion: a congested, failing liver, ascites, and anasarca. {o}Pulmonary oedema comes from left-sided disease, such as mitral stenosis. {h}And hoarseness comes from a large left atrium pressing the left recurrent laryngeal nerve, again a feature of mitral disease.",
   svg,
   [flow("#fv", "t", count=7, dur=1.8, color="#2D6CB0", r=9, note="Systemic venous congestion."), show("#l-t", at=0.6),
    show("#mvt", "o", dur=0.5), flow("#fp", at=0.4, count=6, dur=1.6, color="#C0392B", r=8, note="Pulmonary oedema: a left-sided sign."), show("#l-o", at=0.6),
    pulse("#la", "h", times=2, scale=1.05), drw("#nv", at=0.4, dur=1.2, note="Ortner's syndrome: mitral disease."), show("#l-h", at=0.8)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#mvt", "#nv", "#l-t", "#l-o", "#l-h"]),
 CMP("Right or left",
   "{r}Right-sided valve disease: liver congestion and failure, ascites, anasarca. {l}Left-sided disease: pulmonary oedema, and hoarseness from a big left atrium.",
   SIDE("r", "Tricuspid", "good", ["Hepatic congestion, failure", "Ascites", "Anasarca"]),
   SIDE("l", "Mitral", "bad", ["Pulmonary oedema", "Hoarseness (big LA)"])),
 R("Take home. {a}The right valve backs up into the body, not the lungs. {answer}Pulmonary oedema and hoarseness.",
   [("a", "Tricuspid: **systemic** venous congestion")],
   "A, D"),
])
