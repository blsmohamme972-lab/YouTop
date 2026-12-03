from sb import *
from parts import *
import math

SRC = [("bm", 120, "Bone marrow cells", "sysA", "#E6B94F"), ("ms", 320, "Mesenchymal stem cells", "sysB", "#79B09F"),
       ("ep", 520, "Endothelial progenitor cells", "sysC", "#8A97D4"), ("sk", 720, "Skeletal myoblasts", "muscle-dark", "#C4766A")]
G = lambda x, y: (330 + 0.75 * x, 110 + 0.75 * y)                       # the heart is drawn at 3/4 size
src = ""; paths = ""; settled = ""
for k, (i, y, name, cls, col) in enumerate(SRC):
    src += f'<g id="s-{i}"><circle class="panel" cx="160" cy="{y}" r="58"/>' + "".join(
        f'<circle class="{cls}" cx="{160 + dx}" cy="{y + dy}" r="13"/>' for dx, dy in ((-22, -16), (20, -20), (0, 8), (-26, 22), (26, 20))) + f'<text class="s" x="160" y="{y + 92}" text-anchor="middle">{name}</text></g>'
    tx, ty = G(450, 786)
    paths += f'<path id="f-{i}" fill="none" stroke="none" d="M222 {y} C360 {y} 420 {ty + 60:.0f} {tx:.0f} {ty:.0f}"/>'
    for j in range(k, 12, 4):
        t = (j + 0.5) / 12; x, yy = G(282 + 336 * t, 644 + 146 * math.sin(math.pi * t))
        settled += f'<circle class="c-{i} {cls}" cx="{x:.0f}" cy="{yy:.0f}" r="10"/>'
cx, cy = G(450, 760)
svg = SVG("0 0 900 880", f"""
  {src}
  <g transform="translate(330 110) scale(.75)">{lv_long(LVD)}<path id="scar" class="neutral" d="{SCAR}"/></g>
  {paths}{settled}
  <circle id="r1" class="ln-sysB" fill="none" stroke-width="5" opacity="0" cx="{cx:.0f}" cy="{cy:.0f}" r="30"/><circle id="r2" class="ln-sysB" fill="none" stroke-width="5" opacity="0" cx="{cx:.0f}" cy="{cy:.0f}" r="30"/>
  <g id="l-scar"><text class="s" x="{cx:.0f}" y="790" text-anchor="middle">infarct scar</text></g>
  <g id="l-sig"><text class="good" x="{cx:.0f}" y="846" text-anchor="middle">signals, not new muscle</text></g>
""")
pre = [to("#pa", x=-70, y=20, dur=0.01), to("#pp", x=70, y=20, dur=0.01)]
def send(i, cue, col, note):
    return [pulse(f"#s-{i}", cue, times=1, scale=1.06, note=note), flow(f"#f-{i}", at=0.2, count=4, dur=1.1, color=col, r=10), show(f".c-{i}", at=1.2, stagger=0.1, pop=True)]

save(262, "Cell therapy for heart failure", "53.2", [
 Q("The question. Which of the following stem cell lines have been used in clinical trials for the treatment of cardiac disease?",
   "Which **stem cell lines** have been used in **clinical trials** for cardiac disease?"),
 A("The correct answer is {reveal}E: all of the above. {state}Mesenchymal stem cells, bone marrow cells, endothelial progenitor cells and skeletal myoblasts have all been tried in patients.",
   ["Mesenchymal stem cells", "BMCs", "EPCs", "Skeletal myoblasts", "All of the above"], 4,
   "**All four** cell types have been used in clinical trials for heart disease."),
 DIV,
 D("Four cells, one scar",
   "{a}Bone marrow cells, infused into the infarct artery. {b}Mesenchymal stem cells. {c}Endothelial progenitor cells, taken from the blood. {d}And skeletal myoblasts, injected into the scar at surgery. {p}The gain has been modest, and it comes mostly from the signals the cells release.",
   svg,
   pre + [show("#l-scar", at=0.1)] + send("bm", "a", "#E6B94F", "Bone marrow mononuclear cells.") + send("ms", "b", "#79B09F", "Mesenchymal stem cells.")
   + send("ep", "c", "#8A97D4", "Endothelial progenitor cells.") + send("sk", "d", "#C4766A", "Skeletal myoblasts.")
   + [to("#r1", "p", opacity=1, dur=0.05, note="Paracrine effect: the cells signal; few become heart muscle."), to("#r1", at=0.1, attr={"r": 190}, opacity=0, dur=1.8, ease="power1.out"),
      to("#r2", at=0.8, opacity=1, dur=0.05), to("#r2", at=0.9, attr={"r": 190}, opacity=0, dur=1.8, ease="power1.out"), show("#l-sig", at=0.5)]),
 TB("The trials to know",
    "{a}Skeletal myoblasts were tested in MAGIC. {b}Bone marrow cells in BOOST and REPAIR-AMI. {c}Mesenchymal stem cells in POSEIDON. {d}Progenitor cells in TOPCARE-AMI.",
    ["Cell", "Trial"],
    [ROW(["Skeletal myoblasts", "MAGIC"], "a"), ROW(["Bone marrow cells", "BOOST, REPAIR-AMI"], "b"),
     ROW(["Mesenchymal stem cells", "POSEIDON"], "c"), ROW(["Endothelial progenitor cells", "TOPCARE-AMI"], "d")]),
 R("Take home. {a}Four cell types, modest benefit, mostly by signalling. {answer}All of the above have been used in clinical trials.",
   [("a", "Modest benefit, mostly **paracrine**")],
   "E · **All of the above**"),
])
