from sb import *

ribs = "".join(f'<path id="r{k}" class="ln-neutral" stroke-width="16" opacity=".8" fill="none" d="M320 {y} C480 {y - 14} 660 {y + 10} 800 {y + 70}"/>' for k, y in enumerate((170, 250, 330, 410, 490, 570), 1))
L0, L1 = "M352 110 C352 200 354 300 354 400", "M352 110 C352 230 400 340 474 428"
svg = SVG("0 0 900 900", f"""
  <ellipse class="muscle" cx="490" cy="450" rx="190" ry="165"/>
  <path id="lad" class="artery" style="stroke-width:11" d="M430 310 C468 390 500 480 520 590"/>
  <rect class="panel" x="250" y="100" width="70" height="540" rx="22"/>
  {ribs}
  <path id="lima" class="ln-sysA" stroke-width="10" stroke-linecap="round" fill="none" d="{L0}"/>
  <path id="inc" class="ln-accent" stroke-width="10" stroke-linecap="round" d="M400 452 L620 470"/>
  <text class="mono" x="285" y="80" text-anchor="middle">STERNUM</text>
  <g id="l-lima"><text class="hl" x="130" y="250">LIMA</text><path class="lead" d="M210 240 L344 240"/></g>
  <g id="l-lad"><circle class="dot" cx="514" cy="560" r="6"/><path class="lead" d="M514 560 L600 668"/><text x="610" y="690">LAD</text></g>
  <g id="l-inc"><text class="s" x="640" y="130">small left</text><text class="s" x="640" y="162">thoracotomy</text></g>
  <text id="l-w" class="bad big" x="450" y="780" text-anchor="middle">Wound complications: nearly 10%</text>
  <text id="l-w2" class="s" x="450" y="836" text-anchor="middle">pain, infection, poor healing, lung hernia</text>
""")

save(268, "Minimally invasive coronary surgery", "54.3", [
 Q("The question. Which statement is correct about minimally invasive coronary artery bypass surgery?",
   "Which is correct regarding **minimally invasive coronary artery bypass** surgery?"),
 A("The correct answer is {reveal}D. {state}Wound complications occur in nearly 10 percent of MIDCAB patients.",
   ["Early mortality exceeds 2 percent for MIDCAB", "Less than 5 percent of MIDCAB LIMA-LAD grafts have significant stenosis at angiography",
    "Anastomotic revision is less common with MIDCAB compared with standard CAB", "Wound complications occur in nearly 10 percent of MIDCAB patients",
    "Stroke is more common after multivessel minimally invasive CAB than standard CAB"], 3,
   "**Wound complications** occur in nearly **10 percent** of MIDCAB patients."),
 DIV,
 D("One graft through the ribs",
   "{i}MIDCAB works through a small left anterior thoracotomy. {s}The ribs are spread. {g}The left internal mammary artery is taken down and sewn to the L A D, on the beating heart, with no pump. {w}The price is paid at the wound: spread ribs bring pain, infection and poor healing.",
   svg,
   [show("#l-lima", "i", dur=0.3), show("#l-lad", dur=0.3), drw("#inc", dur=0.7, note="A small left anterior thoracotomy."), show("#l-inc", at=0.4),
    to("#r4", "s", y=-20, dur=0.9, ease="power2.inOut", note="A rib spreader opens the space."), to("#r5", y=22, dur=0.9, ease="power2.inOut"), hide("#inc", dur=0.5),
    to("#lima", "g", attr={"d": L1}, dur=1.6, ease="power2.inOut", note="LIMA to LAD, off pump, on the beating heart."), pulse("#lad", at=1.5, times=2, scale=1.0),
    show("#l-w", "w", note="Chest wall complications are the weak point."), show("#l-w2", at=0.5), to("#r4", stroke="#E8472A", dur=0.5), to("#r5", stroke="#E8472A", dur=0.5)]),
 WN("{a}Early mortality is low, under 1 to 2 percent. {b}Graft stenosis is not that rare, {c}and revision is not less common: the suture line is made through a small opening, on a moving heart. {e}Stroke is not more common, because the aorta is often left untouched.",
    [W("a", 0, "Early mortality is **under 1 to 2 percent**"), W("b", 1, "Graft stenosis is **not that rare**"), W("c", 2, "Revision is **not less common**"), W("e", 4, "Stroke is **not more common**")]),
 R("Take home. {a}A small incision, but spread ribs. {answer}Wound complications occur in nearly 10 percent.",
   [("a", "Small incision, **spread ribs**")],
   "D · **Wound complications in nearly 10 percent**"),
])
