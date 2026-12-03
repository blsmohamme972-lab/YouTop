from sb import *
from atlas import *

FP = "M400 720 C430 620 448 500 466 404 C480 350 516 308 566 270 L760 250"
FA = "M400 720 C440 640 470 580 500 530 C536 500 524 440 506 406 C440 340 440 220 560 172 C660 150 730 240 742 380"
heart_svg = SVG("-110 40 1030 950", f"""
  {DEFS}{heart("tof")}
  <path id="fp" fill="none" stroke="none" d="{FP}"/><path id="fa" fill="none" stroke="none" d="{FA}"/>
  <g id="l-o"><path class="lead" d="M452 430 L60 430"/><circle class="dot" cx="60" cy="430" r="5"/><text class="s" x="48" y="424" text-anchor="end">narrow way</text><text class="s" x="48" y="456" text-anchor="end">to the lungs</text></g>
  <g id="pinch"><path class="accent" d="M430 440 L452 432 L446 456 Z"/><path class="accent" d="M500 452 L478 444 L484 468 Z"/></g>
  <g id="l-p"><text class="good big" x="-96" y="850">Pink</text><text class="s" x="-96" y="890">feeds, grows,</text><text class="s" x="-96" y="922">saturates well</text></g>
  <g id="l-c"><text class="bad big" x="-96" y="850">Cyanosis, spells</text><text class="s" x="-96" y="890">blue blood to the aorta</text></g>
""")
X = lambda m: 150 + m * 110
ticks = "".join(f'<path class="axis" d="M{X(m)} 408 L{X(m)} 432"/><text class="s" x="{X(m)}" y="474" text-anchor="middle">{m}</text>' for m in range(7))
pill = lambda i, x, t, w: f'<g class="opt"><rect class="neutral" x="{x}" y="640" width="{w}" height="56" rx="28"/><text class="s" x="{x + w / 2}" y="677" text-anchor="middle">{t}</text></g>'
plan = SVG("60 200 840 560", f"""
  <rect id="band" class="sysB" x="{X(5)}" y="330" width="110" height="78" rx="14" style="opacity:.55"/>
  <path class="axis" d="M{X(0)} 420 L{X(6) + 40} 420"/>{ticks}<text class="mono" x="{X(6) + 30}" y="520" text-anchor="end">AGE, MONTHS</text>
  <circle id="now" class="sysA" cx="{X(1)}" cy="420" r="17"/><text id="l-now" class="s" x="{X(1)}" y="376" text-anchor="middle">now: pink</text>
  <g id="l-el"><text class="good big" x="{X(5.5)}" y="268" text-anchor="middle">Elective repair</text><text class="s" x="{X(5.5)}" y="308" text-anchor="middle">bigger baby, excellent results</text></g>
  <g id="early"><path class="ln-accent" stroke-width="5" fill="none" d="M{X(2.5)} 440 L{X(2.5)} 560 M{X(2.5) - 12} 546 L{X(2.5)} 562 L{X(2.5) + 12} 546"/>
    <text class="bad" x="{X(2.5)}" y="610" text-anchor="middle">Cyanosis or spells: act earlier</text></g>
  {pill(0, 150, "repair", 150)}{pill(1, 330, "shunt", 150)}{pill(2, 510, "outflow stent", 230)}
""")

save(323, "Tetralogy of Fallot", "68.3", [
 Q("The question. What is the best strategy for a one month old infant with tetralogy of Fallot, without cyanosis?",
   "Best treatment strategy for a **1-month-old** with tetralogy of Fallot **without cyanosis**?"),
 A("The correct answer is {reveal}C. {state}Observe, and operate electively at five to six months of age.",
   ["Immediate definitive surgical repair", "Immediate stent placement in the RV outflow tract", "Observe and electively operate at 5 to 6 months of age",
    "Administration of beta-blocker", "Creation of a systemic to PA shunt"], 2,
   "**Observe**, then repair electively at **5 to 6 months**."),
 DIV,
 D("A question of balance",
   "{t}In tetralogy, the way to the lungs is narrow, and a large septal defect sits under the aorta. {p}If the narrowing is mild, enough blood still reaches the lungs: the baby is pink. {c}If it is tight, blue blood turns to the aorta: cyanosis and spells.",
   heart_svg,
   [show("#l-o", "t", note="A narrow outflow, a large defect, the aorta over the septum."), pulse("#vsd", at=1.6),
    flow("#fp", "p", until="c", count=6, dur=2.2, color="#FBF9F4", r=8, note="Mild narrowing: the lungs are still well supplied."), show("#l-p", at=0.8),
    hide("#l-p", "c", dur=0.3), show("#pinch", pop=True, note="Tight narrowing: right-to-left flow across the defect."), flow("#fa", at=0.4, count=6, dur=2.4, color="#7F92D6", r=9),
    to("#ao .body, #root .body, #neck .body", at=1.0, stroke="#B07A9E", dur=1.4), show("#l-c", at=1.0)],
   hidden=["#l-o", "#pinch", "#l-p", "#l-c"]),
 D("Why wait",
   "{n}This baby is pink and growing, so nothing is needed now. {e}Repair is planned at five to six months, in a bigger child, with excellent results. {x}Earlier repair, a shunt or an outflow stent are kept for cyanosis or spells. A beta blocker is only a bridge.",
   plan,
   [pulse("#now", "n", note="Pink and growing: observe."), show("#l-now"),
    show("#band", "e", note="Elective complete repair at 5 to 6 months."), to("#now", attr={"cx": X(5.5), "cy": 369}, dur=1.6, ease="power1.inOut"), hide("#l-now", dur=0.2), show("#l-el", at=1.0),
    show("#early", "x", note="Cyanosis or spells: intervene earlier."), show(".opt", at=0.8, stagger=0.4, pop=True)],
   hidden=["#band", "#l-now", "#l-el", "#early", ".opt"]),
 R("Take home. {a}Pink tetralogy can wait and grow. {answer}Observe, and operate electively at five to six months.",
   [("a", "No cyanosis, no spells: **no hurry**")],
   "C · **Observe, elective repair at 5 to 6 months**"),
])
