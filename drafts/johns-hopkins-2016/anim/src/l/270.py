from sb import *
from atlas import *

svg = SVG("0 -90 900 1010", f"""
  <ellipse id="brain" class="neutral" cx="450" cy="-20" rx="120" ry="56"/><text class="s" x="450" y="-12" text-anchor="middle">brain</text>
  {DEFS}{ground(420, 850, 280, 22)}
  {tube("M390 200 L390 60 M450 200 L450 40 M510 200 L510 60", 22, "art")}
  {tube("M300 540 C300 300 330 200 450 200 C570 200 600 300 600 520 L600 820", 62, "art")}
  {cel("M196 600 C176 520 250 486 306 508 C372 486 436 536 414 628 C398 700 330 744 292 758 C236 730 206 676 196 600 Z", "muscle")}
  <path id="plq" class="sysA" d="M452 229 C470 196 520 196 548 240 Z"/>
  <path id="can" class="ln-neutral" style="stroke:#5C6068" stroke-width="16" stroke-linecap="round" d="M740 880 L606 800"/>
  <path id="retro" fill="none" stroke="none" d="M600 800 L600 520 C600 300 570 200 450 200"/>
  <path id="deb" fill="none" stroke="none" d="M505 214 C480 205 452 190 450 30"/>
  <g id="l-can"><text class="s" x="640" y="910">femoral arterial cannula</text></g>
  <g id="l-ret"><text class="s" x="650" y="500">blood pumped</text><text class="s" x="650" y="532">backwards</text></g>
  <g id="l-plq"><path class="lead" d="M500 232 L470 318"/><text class="hl" x="450" y="356" text-anchor="middle">plaque</text><text class="hl" x="450" y="394" text-anchor="middle">over 2 mm</text></g>
  <text id="l-st" class="bad big" x="660" y="-10">stroke</text>
  <text id="l-alt" class="good" x="330" y="800" text-anchor="middle">Diseased arch:</text><text id="l-alt2" class="good" x="330" y="840" text-anchor="middle">cannulate centrally</text>
""")

save(270, "Minimally invasive mitral surgery", "54.5", [
 Q("The question. Which of the following is the strongest contraindication to minimally invasive mitral valve surgery?",
   "Which is the **strongest contraindication** to minimally invasive mitral valve surgery?"),
 A("The correct answer is {reveal}C. {state}An atherosclerotic plaque more than 2 millimetres high in the aortic arch.",
   ["Obesity", "Pectus excavatum", "Atherosclerotic plaque >2 mm in height in aortic arch", "Previous right thoracotomy", "Breast augmentation"], 2,
   "**Aortic arch plaque over 2 mm** is the strongest contraindication."),
 DIV,
 D("Blood that runs the wrong way",
   "{n}Through a small chest incision, the arterial cannula usually goes in the femoral artery. {r}So the pump drives blood backwards, up the aorta. {e}At a diseased arch the jet scours the plaque, and debris is carried into the head vessels. {s}With such an arch, cannulate centrally, or open the sternum.",
   svg,
   [drw("#can", "n", dur=0.7, note="Peripheral cannulation: the femoral artery."), show("#l-can", at=0.4),
    flow("#retro", "r", until="s", count=5, dur=2.2, color="#FBF9F4", r=9, note="Retrograde perfusion of the whole aorta."), show("#l-ret", at=0.4),
    pulse("#plq", "e", times=2, scale=1.12, note="Atheroma in the arch is loosened by the retrograde jet."), show("#l-plq", at=0.2),
    flow("#deb", at=1.0, count=4, dur=1.4, color="#25282D", r=7), to("#brain", at=2.2, fill="#E8472A", dur=0.6), show("#l-st", at=2.3),
    show("#l-alt", "s", note="Safer: central aortic cannulation, or a conventional sternotomy."), show("#l-alt2")]),
 WN("{a}Obesity, {b}pectus excavatum, {d}a previous right thoracotomy with its adhesions, {e}and breast implants all make the approach harder. None of them forbids it.",
    [W("a", 0, "Harder exposure, **not forbidden**"), W("b", 1, "Displaced heart, **still possible**"), W("d", 3, "Adhesions: **harder**, not forbidden"), W("e", 4, "The incision is **placed around** the implant")]),
 R("Take home. {a}Femoral cannulation means retrograde flow past the arch. {answer}Arch plaque over 2 millimetres is the strongest contraindication.",
   [("a", "Retrograde flow + arch atheroma = **stroke**")],
   "C · **Aortic arch plaque over 2 mm**"),
])
