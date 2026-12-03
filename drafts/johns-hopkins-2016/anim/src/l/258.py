from sb import *

def box(i, x, name, cls):
    return f'<g id="c{i}"><rect class="{cls}" x="{x}" y="360" width="170" height="150" rx="26"/><text x="{x + 85}" y="448" text-anchor="middle">{name}</text></g>'
def bar(i, x, h):
    return f'<rect class="panel" x="{x + 55}" y="120" width="60" height="210" rx="8"/><rect id="p{i}" class="sysC" style="stroke:none" x="{x + 59}" y="{326 - h}" width="52" height="{h}" rx="5"/>'
X = [30, 250, 470, 690]; H0 = [40, 44, 36, 36]; H1 = [40, 130, 150, 160]
svg = SVG("0 0 900 820", f"""
  <text class="mono" x="450" y="70" text-anchor="middle">FILLING PRESSURES, FROM RIGHT TO LEFT HEART</text>
  <path class="vein" style="stroke-width:30" d="M200 435 L250 435"/><path class="artery" style="stroke-width:30" d="M420 435 L470 435 M640 435 L690 435"/>
  {box(0, X[0], "RV", "muscle")}{box(1, X[1], "Lungs", "neutral")}{box(2, X[2], "LA", "wall")}{box(3, X[3], "LV", "muscle")}
  {"".join(bar(i, X[i], H0[i]) for i in range(4))}
  <path id="route" fill="none" stroke="none" d="M115 435 L775 435"/>
  <g id="l-lv"><text class="s" x="775" y="560" text-anchor="middle">after restoration:</text><text class="s" x="775" y="594" text-anchor="middle">smaller, stiffer</text></g>
  <g id="l-ph"><text class="bad" x="335" y="560" text-anchor="middle">pulmonary</text><text class="bad" x="335" y="594" text-anchor="middle">hypertension</text></g>
  <g id="l-rv"><text class="bad big" x="450" y="720" text-anchor="middle">The right ventricle fails</text></g>
""")

save(258, "Surgical ventricular restoration", "52.3", [
 Q("The question. Which of the following is a relative contraindication to surgical ventricular restoration?",
   "Which is a **relative contraindication** to **surgical ventricular restoration**?"),
 A("The correct answer is {reveal}B: pulmonary hypertension. {state}It means advanced disease and a strained right ventricle, which may not survive the operation.",
   ["Single area of infarction", "Pulmonary hypertension", "Presence of concomitant coronary artery disease", "Presence of severe mitral insufficiency", "Presence of severe tricuspid insufficiency"], 1,
   "**Pulmonary hypertension** is a relative contraindication to ventricular restoration."),
 DIV,
 D("Pressure runs backwards",
   "{n}Blood passes from the right ventricle through the lungs to the left heart. {lv}Restoration leaves a smaller, stiffer left ventricle, and for a time it fills at a higher pressure. {b}That pressure is passed back to the lungs. {rv}A right ventricle that already faces pulmonary hypertension has no reserve left.",
   svg,
   [flow("#route", "n", until="rv", count=5, dur=3.0, color="#D9584A", r=10, note="Right ventricle, lungs, left atrium, left ventricle."),
    to("#c3 rect", "lv", attr={"x": 716, "width": 118, "y": 380, "height": 110}, dur=0.9, note="Smaller cavity: a higher filling pressure at first."), show("#l-lv"),
    to("#p3", at=0.5, attr={"y": 326 - H1[3], "height": H1[3]}, fill="#E8472A", dur=0.9),
    to("#p2", "b", attr={"y": 326 - H1[2], "height": H1[2]}, fill="#E8472A", dur=0.8, note="Left atrial pressure rises, then pulmonary pressure."),
    to("#p1", at=0.7, attr={"y": 326 - H1[1], "height": H1[1]}, fill="#E8472A", dur=0.8), show("#l-ph", at=0.9),
    to("#c0 rect", "rv", fill="#E8472A", stroke="#8E2B1A", attr={"x": 14, "width": 202, "y": 344, "height": 182}, dur=1.0, note="High afterload on a weak right ventricle: it dilates and fails."), show("#l-rv", at=0.6)]),
 TB("The other options",
    "{a}A single area of infarction is the best case for restoration. {b}Coronary disease is bypassed, {c}and severe mitral or tricuspid insufficiency is repaired, at the same operation.",
    ["Finding", "What it means"],
    [ROW(["Single area of infarction", "{+The ideal candidate+}"], "a"), ROW(["Coronary artery disease", "Bypass at the same operation"], "b"),
     ROW(["Severe mitral or tricuspid insufficiency", "Repair at the same operation"], "c"), ROW(["Pulmonary hypertension", "{-Relative contraindication-}"], None, True)]),
 R("Take home. {a}Restoration needs a right ventricle with reserve. {answer}Pulmonary hypertension is a relative contraindication.",
   [("a", "The **right ventricle** must have reserve")],
   "B · **Pulmonary hypertension**"),
])
