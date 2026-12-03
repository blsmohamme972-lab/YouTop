from sb import *
import re

def mix(d0, d1, f):
    a = re.findall(r"-?\d+\.?\d*|[A-Za-z]", d0); b = re.findall(r"-?\d+\.?\d*|[A-Za-z]", d1)
    return " ".join(x if x.isalpha() else f"{float(x) + f * (float(y) - float(x)):.1f}" for x, y in zip(a, b))
SAC0 = "M410 280 C470 240 580 240 644 284 C718 330 750 420 720 512 C698 580 640 628 580 636 C490 632 390 574 358 488 C332 412 346 330 410 280 Z"
SAC1 = "M400 240 C470 190 590 190 670 250 C790 320 840 460 790 580 C750 668 650 716 570 720 C450 716 320 650 280 540 C240 420 300 300 400 240 Z"
chips = ""
for cid, name, y in (("u", "Uraemia", 220), ("i", "Idiopathic", 390), ("n", "Neoplasia", 560)):
    chips += (f'<g id="c-{cid}"><rect id="b-{cid}" class="panel" x="56" y="{y}" width="196" height="66" rx="16"/><text x="154" y="{y + 44}" text-anchor="middle">{name}</text></g>'
              f'<path id="p-{cid}" d="M256 {y + 33} C300 {y + 33} 330 {(y + 480) // 2} 372 {(y + 33 + 470) // 2}" fill="none"/>')

sac = SVG("40 150 820 620", f"""
  <g fill="none" stroke-linecap="round"><path d="M500 300 L486 196" stroke="#C93A3A" stroke-width="40"/><path d="M566 300 L590 204" stroke="#5B8DEF" stroke-width="34"/></g>
  <path id="sac" d="{SAC0}" fill="rgba(217,164,65,.5)" stroke="#F3E3C3" stroke-width="5"/>
  <path class="muscle" d="M420 300 C470 265 570 265 630 300 C695 340 725 420 700 500 C680 560 630 600 580 610 C500 605 410 555 380 480 C355 415 365 340 420 300 Z"/>
  <text class="mono" x="540" y="452" text-anchor="middle" style="fill:rgba(255,255,255,.85)">HEART</text>
  {chips}
  <g id="l-norm"><text class="s" x="780" y="250" text-anchor="middle" style="font-size:24px">normal:</text><text class="s" x="780" y="280" text-anchor="middle" style="font-size:24px">15 to 50 mL</text></g>
  <g id="l-ca"><text class="s" x="154" y="662" text-anchor="middle" style="font-size:23px">lung, breast,</text><text class="s" x="154" y="690" text-anchor="middle" style="font-size:23px">lymphoma</text></g>
""")
LIT = dict(fill="rgba(255,209,102,.2)", stroke="#FFD166", dur=0.4)

pv = SVG("40 90 820 560", """
  <path class="axis" d="M120 130 L120 520 L800 520"/>
  <text class="s" x="120" y="112" text-anchor="middle">Pressure</text>
  <text class="s" x="800" y="562" text-anchor="end">Volume of fluid</text>
  <path class="guide" d="M120 250 L800 250"/><text class="bad" x="136" y="236" style="font-size:26px">tamponade</text>
  <path id="fast" d="M120 506 L250 498 C310 492 340 420 364 150" fill="none" stroke="#F87171" stroke-width="7" stroke-linecap="round"/>
  <path id="slow" d="M120 506 L560 492 C660 482 700 400 726 150" fill="none" stroke="#FFD166" stroke-width="7" stroke-linecap="round"/>
  <g id="t-fast"><text class="bad" x="386" y="330">Fast:</text><text class="bad" x="386" y="366">200 mL</text></g>
  <g id="t-slow"><text class="hl" x="690" y="400" text-anchor="end">Slow:</text><text class="hl" x="690" y="436" text-anchor="end">a litre</text><text class="hl" x="690" y="472" text-anchor="end">or more</text></g>
""")

save(232, "Pericardial effusion", "47.2", [
 Q("The question. The three most common causes of pericardial effusion include uraemia, idiopathic disease, and which other?",
   "The three most common etiologies for **pericardial effusion** include uremia, idiopathic, and:"),
 A("The correct answer is {reveal}C: neoplasia. {state}Uraemia, idiopathic pericarditis and neoplasia lead the list.",
   ["Tuberculosis", "Myocardial infarction", "Neoplasia", "Trauma", "Heart failure"], 2,
   "The three commonest causes: uremia, idiopathic disease and **neoplasia**."),
 DIV,
 D("Three taps that fill the sac",
   "{norm}The pericardial sac normally holds only a little fluid. {u}Three causes fill it most often: uraemia, {i}idiopathic or viral pericarditis, {n}and neoplasia, usually from lung or breast cancer, or lymphoma.",
   sac,
   [show("#l-norm", "norm", note="Normally the sac holds 15 to 50 mL of fluid."),
    to("#b-u", "u", **LIT, note="Uraemia."), flow("#p-u", until="i", count=3, dur=0.9, color="#E9C46A", r=8), to("#sac", attr={"d": mix(SAC0, SAC1, .34)}, dur=1.2, at=0.3), hide("#l-norm", dur=0.3),
    to("#b-i", "i", **LIT, note="Idiopathic, often viral, pericarditis."), flow("#p-i", until="n", count=3, dur=0.9, color="#E9C46A", r=8), to("#sac", attr={"d": mix(SAC0, SAC1, .67)}, dur=1.2, at=0.3),
    to("#b-n", "n", **LIT, note="Neoplasia: most often lung, breast or lymphoma."), flow("#p-n", count=3, dur=0.9, color="#E9C46A", r=8), to("#sac", attr={"d": SAC1}, dur=1.4, at=0.3),
    show("#l-ca", at=0.6)]),
 D("Speed matters more than volume",
   "What matters is speed. {fast}Filled quickly, the stiff sac reaches tamponade with as little as 200 millilitres. {slow}Filled slowly, it stretches, and can hold a litre or more before the heart is compressed.",
   pv,
   [drw("#fast", "fast", dur=1.5, note="Fast filling: the stiff sac reaches tamponade at about 200 mL."), show("#t-fast", at=1.0),
    drw("#slow", "slow", dur=2.2, note="Slow filling: the sac stretches and holds a litre or more."), show("#t-slow", at=1.4)]),
 P("Malignant effusions",
   "{a}Malignant effusions tend to recur after simple drainage, {b}so a pericardial window is often made. {c}Tuberculosis, infarction, trauma and heart failure are less common causes.",
   [I("a", "They recur after simple drainage", None, "bad", "alert"), I("b", "Pericardial window", "Lets the fluid drain continuously", "good", "check"),
    I("c", "Less common causes", "Tuberculosis, infarction, trauma, heart failure")]),
 R("Take home. {a}Uraemia, idiopathic, neoplasia: the three leading causes. {answer}The third is neoplasia.",
   [("a", "**Uremia, idiopathic, neoplasia:** the three leading causes")],
   "C · **Neoplasia**"),
])
