from sb import *

ys = [232, 290, 348, 406, 464, 522]
cut = {(0, 1), (0, 3), (1, 0), (1, 2), (2, 3), (2, 1), (3, 2), (3, 4), (4, 0), (4, 3), (5, 1), (5, 2)}
mm = [(0, 1), (1, 2), (2, 3), (3, 2), (4, 0), (5, 1)]          # where an enzyme starts
els = ""
for i, y in enumerate(ys):
    for j in range(5):
        x = 50 + 160 * j
        cls = "el cut" if (i, j) in cut else "el"
        els += f'<path class="{cls}" d="M{x} {y} q20 -15 40 0 t40 0 t40 0 t40 0" fill="none" stroke="#E9D9B4" stroke-width="7" stroke-linecap="round"/>\n'
smc = ""
for k, (x, y) in enumerate([(120, 262), (330, 260), (560, 262), (760, 260), (220, 320), (450, 318), (680, 320), (130, 378), (360, 376), (600, 378), (790, 376),
                            (250, 436), (480, 434), (700, 436), (140, 494), (390, 492), (620, 494), (800, 492)]):
    smc += f'<ellipse class="{"smc die" if k % 2 else "smc"}" cx="{x}" cy="{y}" rx="30" ry="8" fill="#9B3D3A" stroke="#D98272" stroke-width="2"/>'
pac = ""
for i, j in mm:
    x, y = 50 + 160 * j + 4, ys[i]
    pac += f'<path class="mmp" d="M{x} {y} L{x+19} {y-10} A21 21 0 1 0 {x+19} {y+10} Z" fill="#FFD166" stroke="#0C0B0A" stroke-width="2"/>\n'
pools = ""
for i, j in [(0, 1), (1, 2), (2, 3), (3, 2), (4, 0), (5, 1), (4, 3)]:
    x, y = 50 + 160 * j + 80, ys[i]
    pools += f'<ellipse class="pool" cx="{x}" cy="{y}" rx="62" ry="17" fill="#55688F" opacity=".9"/>'
tgf = "".join(f'<circle class="tgf" cx="{x}" cy="{y}" r="7" fill="#F59E0B"/>' for x, y in [(200, 262), (420, 262), (660, 262), (300, 378), (520, 320), (720, 436), (160, 436), (560, 494)])

svg = SVG("30 60 840 660", f"""
  <rect x="50" y="110" width="800" height="76" fill="#5E1418"/>
  <text class="mono" x="450" y="158" text-anchor="middle" style="fill:rgba(255,255,255,.8)">LUMEN</text>
  <rect x="50" y="186" width="800" height="384" fill="#3A1820"/>
  <rect x="50" y="570" width="800" height="34" fill="#6B5A3C"/>
  {smc}
  {pools}
  {els}
  {tgf}
  {pac}
  <text id="l-media" class="mono" x="840" y="212" text-anchor="end" style="fill:rgba(255,255,255,.75)">MEDIA</text>
  <g id="k1"><path d="M60 664 q12 -12 24 0 t24 0 t24 0" fill="none" stroke="#E9D9B4" stroke-width="7" stroke-linecap="round"/><text x="146" y="676">Elastin</text></g>
  <g id="k2"><circle cx="312" cy="664" r="8" fill="#F59E0B"/><text x="330" y="676">TGF-β</text></g>
  <g id="k3"><path d="M492 664 L511 654 A21 21 0 1 0 511 674 Z" fill="#FFD166"/><text x="528" y="676">MMP</text></g>
  <g id="k4"><ellipse cx="690" cy="664" rx="34" ry="12" fill="#55688F"/><text x="736" y="676">Pools</text></g>
""")

save(191, "Heritable aortic disease", "39.1", [
 Q("The question. Which statement is true of the heritable disorders of the aorta?",
   "Which of the following is **true** regarding **heritable disorders of the aorta**?"),
 A("The correct answer is {reveal}B: enhanced expression of metalloproteinases in Marfan syndrome. {state}The Marfan aortic wall makes more of the enzymes that digest it.",
   ["MFS is caused by a single mutation on chromosome 15", "There is enhanced expression of metalloproteinases in MFS",
    "Type II EDS is associated with vascular complications", "Mutations in COL3A1 cause LDS",
    "Turner and Noonan syndromes are both autosomal recessive disorders"], 1,
   "In Marfan syndrome the aortic wall expresses more **metalloproteinases**, which digest its elastin."),
 DIV,
 D("Inside the Marfan aortic wall",
   "{norm}The aortic media is built of elastic sheets on a scaffold of fibrillin. {fbn}In Marfan syndrome, fibrillin-1 is defective and TGF-beta signalling runs high. {mmp}The wall makes more metalloproteinases, which digest elastin. {weak}The sheets fragment, and the wall weakens.",
   svg,
   [drw(".el", "norm", dur=0.7, stagger=0.015, note="Normal media: sheets of elastin on a scaffold of fibrillin."), show("#k1", at=0.5),
    show(".tgf", "fbn", pop=True, stagger=0.08, dur=0.35, note="Defective fibrillin-1 sets TGF-β free: its signalling runs high."), show("#k2", at=0.3),
    show(".mmp", "mmp", pop=True, stagger=0.1, dur=0.35, note="More metalloproteinases (MMP): enzymes that digest elastin."), show("#k3", at=0.2),
    to(".mmp", x=118, dur=1.6, ease="none", at=0.7), hide(".cut", dur=0.5, stagger=0.08, at=0.9),
    hide(".mmp, .tgf", "weak", dur=0.4),
    show(".pool", stagger=0.1, dur=0.5, note="Fragmented elastin and pooled matrix: cystic medial degeneration."), show("#k4", at=0.3),
    hide(".die", dur=0.6, stagger=0.1, at=0.4)]),
 F("What it leads to", "The result is {root}an aneurysm of the aortic root, {arch}with a normal aorta beyond it.",
   "lib:images/cohn-adult-cardiac-5e/fig-48.11.jpg", "Cohn, Cardiac Surgery in the Adult, 5th ed., Fig. 48-11",
   [M("ring", "root", x=0.29, y=0.47, r=0.2, label="Root aneurysm", tone="bad", side="bottom"),
    M("pointer", "arch", x=0.62, y=0.2, label="Normal calibre beyond", side="bottom")]),
 TB("The syndromes, sorted out",
    "{m}Marfan: fibrillin-1, chromosome 15, over a thousand mutations. {l}Loeys-Dietz: TGF-beta receptors. {e}Vascular Ehlers-Danlos: collagen 3. {t}Turner is chromosomal; {n}Noonan, autosomal dominant.",
    ["Syndrome", "Cause"],
    [ROW(["Marfan", "FBN1 (fibrillin-1), chr 15: over 1,000 mutations"], "m", True), ROW(["Loeys-Dietz", "TGFBR1, TGFBR2"], "l"),
     ROW(["Vascular EDS (type IV)", "COL3A1 (collagen III)"], "e"), ROW(["Turner", "45,X: chromosomal"], "t"), ROW(["Noonan", "Autosomal dominant"], "n")]),
 R("Take home. {a}Defective fibrillin, more TGF-beta, more metalloproteinases, a weaker wall. {answer}Metalloproteinases are enhanced in Marfan syndrome.",
   [("a", "Defective fibrillin-1, more TGF-β, more **MMP**, weaker wall")],
   "B · **Metalloproteinase** expression is enhanced in Marfan syndrome"),
])
