from sb import *
from atlas import *

C = (330, 440)
def node(i, x, y, w, t, cls):
    return f'<g id="{i}"><rect class="{cls}" x="{x - w / 2}" y="{y - 30}" width="{w}" height="60" rx="30"/><text x="{x}" y="{y + 11}" text-anchor="middle">{t}</text></g>'
ARR = lambda i, d: f'<path id="{i}" class="line" fill="none" d="{d}"/>'
causes = "".join(f'<text id="c{k}" class="bad" x="640" y="{y}">{t}</text>' for k, (y, t) in enumerate(((300, "Hypoxia"), (360, "Acidosis"), (420, "Agitation, pain"), (480, "Polycythemia"))))
svg1 = SVG("40 150 900 620", f"""
  {DEFS}{ground(330, 716, 250)}{arteriole(*C)}
  <g id="l-m"><path class="lead" d="M508 330 L640 230"/><circle class="dot" cx="640" cy="230" r="5"/><text class="s" x="654" y="238">smooth muscle</text></g>
  {causes}
  <g id="l-r"><text class="bad big" x="640" y="580">Resistance rises</text></g>
""")
svg2 = SVG("40 150 900 620", f"""
  {DEFS}{ground(330, 716, 250)}{arteriole(*C, r=70)}
  {node("n-no", 730, 220, 110, "NO", "sysB")}{ARR("a1", "M730 256 L730 318 M718 304 L730 320 L742 304")}
  {node("n-cg", 730, 356, 150, "cGMP", "sysA")}{ARR("a2", "M730 392 L730 454 M718 440 L730 456 L742 440")}
  <text id="n-rx" class="good" x="730" y="500" text-anchor="middle">muscle relaxes</text>
  <g id="pde"><path class="accent" d="M892 356 L856 336 A42 42 0 1 1 856 376 Z"/><text class="s" x="892" y="432" text-anchor="middle">PDE-5</text></g>
  <path id="cut" class="ln-accent" stroke-width="5" fill="none" d="M846 356 L814 356 M824 346 L812 356 L824 366"/>
  <g id="sil"><path d="M892 200 L930 232 L892 264 L854 232 Z" fill="#7F92D6" stroke="#46539A" stroke-width="3.5" stroke-linejoin="round"/><text class="s" x="880" y="182" text-anchor="middle">sildenafil</text></g>
  <path id="blk" class="line" fill="none" d="M892 268 L892 300 M874 300 L910 300"/>
  <g id="l-o"><text class="good big" x="640" y="600">The artery opens</text><text class="s" x="640" y="640">resistance falls</text></g>
""")

save(287, "Pulmonary vascular resistance", "60.2", [
 Q("The question. Which of the following decreases pulmonary vascular resistance?",
   "Which of the following **decreases PVR**?"),
 A("The correct answer is {reveal}E: sildenafil. {state}It relaxes the pulmonary arteries.",
   ["Hypoxia", "Acidosis", "Polycythemia", "Agitation", "Sildenafil"], 4,
   "**Sildenafil** decreases pulmonary vascular resistance."),
 DIV,
 D("What tightens the vessel",
   "{v}Here is a small pulmonary artery, cut across: a ring of smooth muscle around the lumen. {h}Hypoxia and acidosis make the muscle contract. {g}So do agitation and pain, through catecholamines. {p}And polycythemia thickens the blood itself. All four raise resistance.",
   svg1,
   [show("#l-m", "v", note="Resistance is set by the smooth muscle around the lumen."),
    show("#c0, #c1", "h", stagger=0.5, note="Hypoxia and acidosis constrict the pulmonary arteries."), to("#lumen", at=0.3, attr={"d": ring(*C, 92)}, dur=1.2), to("#endo", at=0.3, attr={"d": ring(*C, 104)}, dur=1.2),
    show("#c2", "g", note="Agitation and pain: catecholamines constrict further."), to("#lumen", at=0.3, attr={"d": ring(*C, 66)}, dur=1.2), to("#endo", at=0.3, attr={"d": ring(*C, 78)}, dur=1.2),
    show("#c3", "p", note="Polycythemia: thicker blood, more resistance."), to("#lumen", at=0.3, fill="#8E9ADB", dur=1.0), show("#l-r", at=1.6)],
   hidden=["#l-m", "#c0", "#c1", "#c2", "#c3", "#l-r"]),
 D("What opens it",
   "{no}Nitric oxide makes cyclic G M P, the signal that relaxes the muscle. {pde}Phosphodiesterase five destroys that signal. {s}Sildenafil blocks the enzyme. Cyclic G M P lasts longer, and the artery opens.",
   svg2,
   [show("#n-no", "no", pop=True, note="Nitric oxide raises cyclic GMP, which relaxes smooth muscle."), drw("#a1", at=0.4, dur=0.4), show("#n-cg", at=0.8, pop=True), drw("#a2", at=1.4, dur=0.4), show("#n-rx", at=1.8),
    show("#pde", "pde", pop=True, note="Phosphodiesterase-5 breaks cyclic GMP down."), drw("#cut", at=0.5, dur=0.4), to("#n-cg", at=0.9, opacity=0.35, dur=0.6),
    show("#sil", "s", pop=True, note="Sildenafil blocks PDE-5: cyclic GMP lasts longer."), drw("#blk", at=0.4, dur=0.3), to("#pde, #cut", at=0.7, opacity=0.25, dur=0.5), to("#n-cg", at=1.0, opacity=1, dur=0.5),
    to("#lumen", at=1.6, attr={"d": ring(*C, 150)}, dur=1.6), to("#endo", at=1.6, attr={"d": ring(*C, 162)}, dur=1.6), show("#l-o", at=2.4)],
   hidden=["#n-no", "#a1", "#n-cg", "#a2", "#n-rx", "#pde", "#cut", "#sil", "#blk", "#l-o"]),
 P("After a child's heart operation",
   "{a}Oxygen, mild alkalosis and sedation keep resistance low. {b}Sildenafil also helps to wean inhaled nitric oxide.",
   [I("a", "**Oxygen, mild alkalosis, sedation**: resistance stays low"), I("b", "Sildenafil helps to **wean inhaled nitric oxide**")]),
 R("Take home. {a}Hypoxia, acidosis, thick blood and agitation tighten. {answer}Sildenafil lowers pulmonary vascular resistance.",
   [("a", "Hypoxia, acidosis, polycythemia, agitation: **PVR up**")],
   "E · **Sildenafil lowers PVR**"),
])
