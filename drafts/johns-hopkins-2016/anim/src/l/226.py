from sb import *
from math import sin, pi

def helix(x0, y, n=5, w=48, a=22):
    s1, s2, rungs = f"M{x0} {y}", f"M{x0} {y}", ""
    for k in range(n):
        x = x0 + k * w
        up = -a if k % 2 == 0 else a
        s1 += f" Q{x + w / 2} {y + 2 * up} {x + w} {y}"
        s2 += f" Q{x + w / 2} {y - 2 * up} {x + w} {y}"
        rungs += f'<path d="M{x + w / 2} {y - a + 4} L{x + w / 2} {y + a - 4}" stroke="rgba(255,255,255,.45)" stroke-width="3"/>'
    return (f'{rungs}<path d="{s1}" fill="none" stroke="#7DD3FC" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="{s2}" fill="none" stroke="#E5EAF0" stroke-width="6" stroke-linecap="round"/>')
def heart(hid, cx, cy):
    return f'''<g id="{hid}">
    <path d="M{cx - 96} {cy - 70} C{cx - 190} {cy - 60} {cx - 190} {cy + 60} {cx - 96} {cy + 70}" fill="none" stroke="#6E2A2A" stroke-width="16" stroke-linecap="round"/>
    <circle class="out" cx="{cx}" cy="{cy}" r="112" fill="#9B3D3A" stroke="#D98272" stroke-width="4"/>
    <ellipse class="cav" cx="{cx}" cy="{cy}" rx="80" ry="80" fill="#2B0E11"/>
    <text class="mono lvt" x="{cx}" y="{cy + 9}" text-anchor="middle">LV</text></g>'''

svg = SVG("40 60 820 750", f"""
  {helix(330, 130)}
  <circle id="mut" cx="450" cy="130" r="13" fill="#F87171" stroke="#0C0B0A" stroke-width="3"/>
  <g id="l-gene"><text class="bad" x="600" y="140">One mutation</text></g>
  <path id="la" d="M400 172 C340 240 280 270 250 318" fill="none" stroke="rgba(255,255,255,.5)" stroke-width="3" stroke-dasharray="4 9" stroke-linecap="round"/>
  <path id="lb" d="M500 172 C560 240 620 270 650 318" fill="none" stroke="rgba(255,255,255,.5)" stroke-width="3" stroke-dasharray="4 9" stroke-linecap="round"/>
  {heart("ha", 250, 460)}
  {heart("hb", 650, 460)}
  <text class="mono" x="250" y="620" text-anchor="middle">BROTHER A</text>
  <text class="mono" x="650" y="620" text-anchor="middle">BROTHER B</text>
  <text class="s" x="96" y="470" text-anchor="middle" style="font-size:22px">septum</text>
  <g id="t-a"><text class="bad" x="250" y="668" text-anchor="middle">Massive</text><text class="bad" x="250" y="704" text-anchor="middle">hypertrophy</text></g>
  <g id="t-b"><text class="good" x="650" y="668" text-anchor="middle">Almost</text><text class="good" x="650" y="704" text-anchor="middle">normal</text></g>
  <g id="t-so"><text class="big hl" x="450" y="786" text-anchor="middle">Genotype does not predict phenotype</text></g>
""")

save(226, "Hypertrophic cardiomyopathy", "46.1", [
 Q("The question. Which of these is not true of the morphology of hypertrophic cardiomyopathy?",
   "Which of the following is **not true** regarding morphology of **HCM**?"),
 A("The correct answer is {reveal}A: the phenotype closely correlates with the genotype. {state}That is false: the same mutation gives very different hearts.",
   ["The phenotype closely correlates with the genotype", "Up to 20 percent of patients will have anomalies of the papillary muscles",
    "Coronary flow reserve is reduced", "CAD is present in 5 to 15 percent of patients", "LAD muscular bridging is found in 15 percent"], 0,
   "In HCM the phenotype does **not** closely follow the genotype."),
 DIV,
 D("One mutation, two hearts",
   "{same}Two brothers carry exactly the same mutation. {a}In one, the septum grows massively thick. {b}In the other, the heart looks almost normal. {so}The gene does not predict the heart, so every carrier is followed with echocardiography.",
   svg,
   [pulse("#mut", "same", times=2, scale=1.4, note="Two brothers carry exactly the same mutation."), show("#l-gene"), drw("#la, #lb", dur=0.9, at=0.5),
    to("#ha .cav", "a", attr={"rx": 30, "ry": 56, "cx": 286}, dur=1.8, note="In one, the septum grows massively thick."),
    to("#ha .out", attr={"r": 124}, dur=1.8), to("#ha .lvt", attr={"x": 286}, dur=1.8, opacity=0.9), show("#t-a", at=1.0),
    to("#hb .cav", "b", attr={"rx": 74, "ry": 74}, dur=1.2, note="In the other, the heart looks almost normal."), show("#t-b", at=0.6),
    show("#t-so", "so", pop=True, note="So every carrier of the mutation is followed with echocardiography.")]),
 TB("The true statements",
    "The other statements are true. {p}Papillary muscle anomalies in up to 20 percent. {f}A reduced coronary flow reserve. {c}Coronary disease in 5 to 15 percent, {b}and a muscular bridge over the LAD in 15.",
    ["Finding in HCM", "How often"],
    [ROW(["Papillary muscle anomalies", "Up to 20%"], "p"), ROW(["Reduced coronary flow reserve", "Usual"], "f"),
     ROW(["Coronary artery disease", "5 to 15%"], "c"), ROW(["Muscular bridge over the LAD", "About 15%"], "b")]),
 R("Take home. {a}One mutation, many faces. {answer}In hypertrophic cardiomyopathy the phenotype does not closely follow the genotype.",
   [("a", "One mutation, **many faces**: screen every carrier with echo")],
   "A · Phenotype does **not** closely correlate with genotype"),
])
