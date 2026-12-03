from sb import *
from atlas import *

X0, X1 = 150, 910
def wave(y, amp=9, step=38, x0=X0 + 6, x1=X1 - 6):
    d = f"M{x0} {y}"; x = x0; s = 1
    while x < x1:
        d += f" Q{x + step / 2:.0f} {y - amp * s} {min(x + step, x1):.0f} {y}"; x += step; s = -s
    return d
rect = lambda y0, y1: f"M{X0} {y0} L{X1} {y0} L{X1} {y1} L{X0} {y1} Z"
LAM = (322, 367, 412, 457, 502, 547)
el = lambda extra: "".join(f'<path d="{wave(y)}" fill="none" stroke="#6E5212" stroke-width="5.5" stroke-linecap="round" {extra}/>' for y in LAM)
nuc = "".join(f'<ellipse cx="{x}" cy="{y}" rx="17" ry="6" fill="#A9574A" opacity=".55"/>' for j, y in enumerate((344, 389, 434, 479, 524, 569)) for x in range(210 + (j % 2) * 55, 880, 110))
VV = ((300, 684), (566, 704), (792, 676))
vasa = "".join(f'<circle cx="{x}" cy="{y}" r="19" fill="#D9584A" stroke="#8C2B21" stroke-width="3.5"/><circle cx="{x}" cy="{y}" r="9" fill="#6E1D16"/>' for x, y in VV)
inf = "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="11" fill="#B07A9E" stroke="#4C2C44" stroke-width="3"/>' for x, y in VV for dx, dy in ((-40, -18), (36, -26), (44, 22), (-34, 30)))
col = "".join(f'<path d="{wave(y, 6, 76)}" fill="none" stroke="#C9B67E" stroke-width="5" stroke-linecap="round"/>' for y in (628, 742))
rbc = "".join(f'<ellipse cx="{x}" cy="{y}" rx="15" ry="8" fill="#D9584A" stroke="#8C2B21" stroke-width="2.5"/>' for x, y in ((230, 222), (360, 240), (500, 218), (640, 242), (770, 224), (860, 244)))
svg = SVG("-60 130 1080 800", f"""
  {DEFS}{ground(530, 800, 380)}
  <path d="{rect(190, 264)}" fill="{RED}"/>{rbc}
  {vol(rect(286, 592), "mus", "media", sw=0)}{nuc}<g id="el">{el("")}</g><g id="elf">{el('stroke-dasharray="26 30"')}</g>
  {vol(rect(592, 772), "tis", "adv", sw=0)}{col}{vasa}<g id="inf">{inf}</g>
  <path id="intima" d="{rect(264, 286)}" fill="#FBF6EA" stroke="#A8935F" stroke-width="2.5"/>
  <path d="{rect(190, 772)}" fill="none" stroke="#7C3A30" stroke-width="4" stroke-linejoin="round"/><path d="M{X0} 592 L{X1} 592" stroke="#7C3A30" stroke-width="3"/>
  <path id="e1" fill="none" stroke="none" d="M300 664 C280 600 330 520 300 420"/><path id="e2" fill="none" stroke="none" d="M566 684 C590 610 540 520 570 400"/><path id="e3" fill="none" stroke="none" d="M792 656 C770 590 820 510 790 430"/>
  <text class="mono" x="130" y="236" text-anchor="end">LUMEN</text>
  <g id="l-i"><text class="s" x="130" y="284" text-anchor="end">intima</text></g>
  <g id="l-m"><text class="s" x="130" y="430" text-anchor="end">media:</text><text class="s" x="130" y="462" text-anchor="end">elastic sheets</text></g>
  <g id="l-a"><text class="s" x="130" y="676" text-anchor="end">adventitia,</text><text class="s" x="130" y="708" text-anchor="end">small vessels</text></g>
  <g id="l-b"><text class="big" x="530" y="850" text-anchor="middle">Long blamed on the media alone</text></g>
  <g id="l-x"><text class="bad big" x="530" y="850" text-anchor="middle">The adventitia joins in</text><text class="s" x="530" y="892" text-anchor="middle">inflammation, enzymes and signals from the outer coat</text></g>
""")
H = ["#elf", "#inf", "#l-i", "#l-m", "#l-a", "#l-b", "#l-x"]

save(383, "Connective tissue disorders", "82.1", [
 Q("The question. Which is correct regarding the pathophysiology of connective tissue disorders?",
   "Which is correct regarding the **pathophysiology of connective tissue disorders**?"),
 A("The correct answer is {reveal}E. {state}Molecular events in the adventitia may have a role in aneurysm formation.",
   ["Marfan syndrome is caused by deficiency of fibrillin-2", "Ehlers-Danlos vascular type is associated with alteration of type I collagen", "Bicuspid aortic valve aneurysms are caused by altered elastin production",
    "Increased TGF-β signaling leads to decreased collagen synthesis", "Molecular events in the adventitia may have a role in aneurysm formation"], 4,
   "The **adventitia** may have a role in aneurysm formation."),
 DIV,
 D("Three coats of the aortic wall",
   "{i}The aortic wall has three coats: a thin intima, {m}a thick media of elastic sheets and smooth muscle, {a}and the adventitia outside, with its own small vessels. {b}Aneurysms were long blamed on the media alone.",
   svg,
   [show("#l-i", "i", note="Intima."), pulse("#intima", at=0.2), show("#l-m", "m", note="Media: elastic lamellae and smooth muscle."), pulse("#el", at=0.2),
    show("#l-a", "a", note="Adventitia: collagen, fibroblasts and the vasa vasorum."), pulse("#adv", at=0.2),
    show("#l-b", "b", note="Classically: a failure of the media.")],
   hidden=H),
 D("The outer coat is not a bystander",
   "{i}Inflammatory cells gather around the small vessels of the adventitia. {e}They release matrix degrading enzymes and signals, which spread inward. {f}The elastic sheets break up, and the wall weakens.",
   svg,
   [show("#inf", "i", stagger=0.08, pop=True, note="Inflammation around the vasa vasorum of the adventitia."), show("#l-a", dur=0.2),
    flow("#e1", "e", until="f", count=5, dur=1.8, color="#E8782A", r=7, note="Matrix-degrading enzymes and signalling spread into the media."), flow("#e2", "e", at=0.2, until="f", count=5, dur=1.8, color="#E8782A", r=7), flow("#e3", "e", at=0.4, until="f", count=5, dur=1.8, color="#E8782A", r=7),
    hide("#el", "f", dur=1.0, note="The elastic lamellae fragment and the wall weakens."), show("#elf", dur=1.0), show("#l-x", at=0.6)],
   hidden=H),
 WN("{a}Marfan syndrome is a deficiency of fibrillin one, not two. {b}Vascular Ehlers Danlos is a defect of type three collagen. {d}And excess TGF beta increases collagen synthesis and remodelling.",
    [W("a", 0, "Marfan: **fibrillin-1**"), W("b", 1, "Vascular Ehlers-Danlos: **type III** collagen"), W("d", 3, "TGF-β **increases** collagen synthesis")]),
 R("Take home. {a}An aneurysm is not a failure of the media alone. {answer}Molecular events in the adventitia may have a role in aneurysm formation.",
   [("a", "Inflammation and enzymes **from the outer coat**")],
   "E · **The adventitia takes part**"),
])
