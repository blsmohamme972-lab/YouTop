from sb import *
from atlas import *

def rr(x, y, w, h, r): return f"M{x + r} {y} L{x + w - r} {y} C{x + w} {y} {x + w} {y + h} {x + w - r} {y + h} L{x + r} {y + h} C{x} {y + h} {x} {y} {x + r} {y} Z"
cellsE = "".join(f'<g id="e{i}">' + vol(rr(40 + i * 154, 470, 148, 62, 30), "tis", lx=.3, ly=.1) + f'<ellipse cx="{114 + i * 154}" cy="502" rx="26" ry="12" fill="#A8935F"/></g>' for i in range(6))
tf = lambda x, y, i="": f'<path class="sysC{i}" style="stroke-width:3" d="M{x} {y - 17} L{x + 15} {y} L{x} {y + 17} L{x - 15} {y} Z"/>'
TFs = "".join(tf(x, 566) for x in (90, 200, 300, 690, 800, 910)) + '<g id="tfx">' + "".join(tf(x, 566, " x") for x in (400, 500, 590)) + '</g>'
smc = "".join(vol(f"M{60 + i * 190 + (j % 2) * 90} {676 + j * 62} C{120 + i * 190 + (j % 2) * 90} {650 + j * 62} {180 + i * 190 + (j % 2) * 90} {650 + j * 62} {240 + i * 190 + (j % 2) * 90} {676 + j * 62} C{180 + i * 190 + (j % 2) * 90} {702 + j * 62} {120 + i * 190 + (j % 2) * 90} {702 + j * 62} {60 + i * 190 + (j % 2) * 90} {676 + j * 62} Z", "mus", sw=2.5) for j in range(2) for i in range(5 - (j % 2)))
rbc = lambda x, y: f'<ellipse cx="{x}" cy="{y}" rx="24" ry="13" fill="#D9584A" stroke="#8C2B21" stroke-width="3"/><ellipse cx="{x}" cy="{y}" rx="10" ry="5" fill="#B03D31"/>'
plt = lambda x, y: f'<ellipse cx="{x}" cy="{y}" rx="13" ry="9" fill="#F6DC93" stroke="#9A7420" stroke-width="2.5"/>'
clot = ('<g id="clot"><path d="M360 536 L470 380 M430 536 L560 372 M520 536 L610 400 M640 536 L520 372 M580 536 L440 384 M380 470 L640 440 M390 420 L620 500" fill="none" stroke="#8C7A46" stroke-width="4" stroke-linecap="round"/>'
        + rbc(470, 470) + rbc(560, 430) + rbc(520, 500) + plt(400, 520) + plt(450, 522) + plt(505, 530) + plt(560, 520) + plt(610, 524) + plt(430, 440) + plt(600, 470) + plt(510, 400) + '</g>')
up = lambda x: f'<path d="M{x} 456 L{x} 396 M{x - 12} 412 L{x} 394 L{x + 12} 412" fill="none" stroke="#2F7D5B" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
svg = SVG("0 60 1000 860", f"""
  {DEFS}<rect x="24" y="150" width="952" height="330" fill="{RED}"/><rect x="24" y="528" width="952" height="92" fill="#EFE1C6"/><rect x="24" y="620" width="952" height="170" fill="#F4C6BA" opacity=".5"/>
  <path d="M40 590 C120 570 200 606 280 588 S440 572 520 592 S700 604 780 586 S900 580 960 594" fill="none" stroke="#C9B48A" stroke-width="4"/>
  {smc}{TFs}{cellsE}
  <path id="f1" d="M30 250 L970 250" fill="none" stroke="none"/><path id="f2" d="M30 360 L970 360" fill="none" stroke="none"/>
  <text class="mono" x="44" y="196">BLOOD</text><text class="mono" x="44" y="836">SMOOTH MUSCLE</text>
  {lab("l-e", 60, 110, "endothelium: one layer of cells", (114, 478), frm=(110, 124))}
  {lab("l-t", 60, 110, "tissue factor, under the lining", (196, 552), "", frm=(192, 124))}
  <g id="no">{up(150)}{up(770)}{up(900)}<text class="good" x="60" y="110">nitric oxide, prostacyclin, thrombomodulin</text></g>
  {lab("l-x", 60, 110, "Lining lost: tissue factor meets the blood", cls="bad")}
  {clot}
  {lab("l-c", 660, 330, ["a clot", "begins"], (610, 440), "bad", frm=(656, 330))}
""")

save(112, "Endothelium", "23.2", [
 Q("The question. Which is true regarding the function of the endothelium?",
   "Which is true regarding the function of the **endothelium**?"),
 A("The correct answer is {reveal}C. {state}The endothelium limits the initiation of clots by covering tissue factor.",
   ["Stores protein C and presents tissue factor to circulating blood", "Prevents exposure to thrombomodulin", "Limits initiation of clots by covering tissue factor",
    "Blocks release of nitric oxide from underlying smooth muscle cells", "Provides fertile surface for initiation of thrombus"], 2,
   "It limits clotting by **covering tissue factor**."),
 DIV,
 D("A lining that hides the trigger",
   "{i}The endothelium is a single layer of cells that lines every vessel. {t}Beneath it, in the wall, lies tissue factor, the trigger of coagulation. The intact lining covers it, so the blood never meets it. {a}The cells also carry thrombomodulin, and release nitric oxide and prostacyclin: an anticoagulant surface. {d}When the lining is damaged, tissue factor is exposed to the blood, {c}and a clot begins, exactly there.",
   svg,
   [flow("#f1", "i", until="d", count=5, dur=3.0, color="#D9584A", r=15, note="The endothelium: a single layer of cells between blood and wall."), flow("#f2", at=0.6, until="d", count=4, dur=3.6, color="#D9584A", r=15), show("#l-e", at=0.3),
    hide("#l-e", "t", dur=0.2), show("#l-t", note="Tissue factor lies under the intact lining: blood never meets it."), pulse("#tfx", at=0.4, times=2, scale=1.15),
    hide("#l-t", "a", dur=0.2), show("#no", note="Thrombomodulin, nitric oxide and prostacyclin keep the surface anticoagulant."),
    hide("#no", "d", dur=0.2), hide("#e2, #e3", dur=0.7, note="Injury strips the lining: tissue factor is exposed to the blood."), to("#tfx .x", at=0.5, fill="#E8472A", stroke="#8E2B1A", dur=0.6), show("#l-x", at=0.3),
    show("#clot", "c", pop=True, dur=1.2, note="Tissue factor meets factor VII, and clotting begins."), show("#l-c", at=0.6)],
   hidden=["#l-e", "#l-t", "#no", "#l-x", "#clot", "#l-c"]),
 WN("{a}The endothelium does not present tissue factor: it hides it. {b}It carries thrombomodulin on its own surface. {d}It makes nitric oxide itself. {e}And a healthy lining resists thrombus.",
    [W("a", 0, "It **hides** tissue factor"), W("b", 1, "It **carries** thrombomodulin"), W("d", 3, "It **releases** nitric oxide itself"), W("e", 4, "Healthy lining **resists** thrombus")]),
 R("Take home. {a}Intact endothelium is an anticoagulant cover over a procoagulant wall. {answer}It limits the initiation of clots by covering tissue factor.",
   [("a", "Damage exposes **tissue factor**: clotting starts")],
   "C · **Covers tissue factor**, limiting clot initiation"),
])
