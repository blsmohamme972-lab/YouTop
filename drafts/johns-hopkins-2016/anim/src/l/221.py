from sb import *

def tube(y, tid):
    return (f'<rect x="120" y="{y}" width="660" height="100" fill="#5E1418"/>'
            f'<path d="M120 {y} L780 {y} M120 {y+100} L780 {y+100}" fill="none" stroke="#C98A8A" stroke-width="12" stroke-linecap="round"/>'
            f'<path id="f-{tid}" d="M110 {y+50} L790 {y+50}" fill="none"/><path id="b-{tid}" d="M110 {y+50} L350 {y+50}" fill="none"/>'
            f'<rect id="c-{tid}" x="356" y="{y+10}" width="188" height="80" rx="34" fill="#7F1D1D" stroke="#450A0A" stroke-width="4"/>')
dots = ""
for i in range(100):
    r, c = divmod(i, 25)
    cls = "dot hit" if i in (7, 38, 61, 90) else "dot"
    dots += f'<circle class="{cls}" cx="{138 + c * 26}" cy="{652 + r * 26}" r="8.5" fill="#3B4350"/>'
y2 = 420
svg = SVG("40 70 820 750", f"""
  <text class="mono" x="120" y="124">PULMONARY ARTERY</text>
  {tube(150, "a")}
  {tube(y2, "o")}
  <g id="web"><path d="M340 {y2+6} C400 {y2+38} 500 {y2+38} 560 {y2+6} Z" fill="#E8DCC0"/><path d="M340 {y2+94} C400 {y2+62} 500 {y2+62} 560 {y2+94} Z" fill="#E8DCC0"/>
    <path d="M410 {y2+30} L430 {y2+72} M470 {y2+30} L490 {y2+72}" fill="none" stroke="#E8DCC0" stroke-width="8" stroke-linecap="round"/></g>
  <g id="l-a"><text class="good" x="450" y="298" text-anchor="middle">Dissolves within weeks</text><text class="s" x="450" y="332" text-anchor="middle">most patients</text></g>
  <g id="l-o"><text class="bad" x="450" y="568" text-anchor="middle">Organises into fibrous scar</text></g>
  <g id="grid">{dots}</g>
  <g id="l-p"><text class="hl" x="450" y="798" text-anchor="middle">3 to 5 of every 100</text></g>
""")

save(221, "Chronic thromboembolic disease", "45.1", [
 Q("The question. What percentage of patients with acute pulmonary embolism go on to develop chronic thromboembolic pulmonary hypertension?",
   "What percentage of patients with **acute PE** will go on to develop **CTEPH**?"),
 A("The correct answer is {reveal}D: 3 to 5 percent. {state}About 3 to 5 percent of acute emboli end in CTEPH.",
   ["15 to 20 percent", "10 to 15 percent", "5 to 10 percent", "3 to 5 percent", "Less than 2 percent"], 3,
   "About **3 to 5%** of patients with an acute pulmonary embolism develop CTEPH."),
 DIV,
 D("Two fates of a clot",
   "{pe}After an acute pulmonary embolism, {lyse}the clot dissolves within weeks in most patients. {org}But in a few it does not: it organises into fibrous tissue, fixed to the arterial wall. {pct}That happens in 3 to 5 of every 100 patients, and their pulmonary pressure rises.",
   svg,
   [show("#c-a, #c-o", "pe", pop=True, note="An acute embolus lodges in a pulmonary artery."),
    flow("#b-a", until="lyse", count=3, dur=1.2), flow("#b-o", until="org", count=3, dur=1.2),
    to("#c-a", "lyse", scale=0, opacity=0, transformOrigin="50% 50%", dur=1.8, note="In most patients the clot dissolves within weeks."),
    flow("#f-a", count=5, dur=1.8, at=1.2), show("#l-a", at=1.0),
    to("#c-o", "org", attr={"height": 30, "y": y2 + 35}, fill="#E8DCC0", opacity=0, dur=1.6, note="In a few it organises into fibrous tissue, fixed to the wall."),
    show("#web", dur=1.2, at=0.5), flow("#f-o", count=2, dur=3.2, r=6, at=1.4), show("#l-o", at=1.0),
    show("#grid", "pct", dur=0.5, note="3 to 5 in every 100: chronic thromboembolic pulmonary hypertension."),
    to(".hit", fill="#FFD166", attr={"r": 11}, dur=0.4, stagger=0.2, at=0.7), show("#l-p", at=0.9)]),
 F("What the clot becomes", "{sp}This is what it becomes: a fibrous cast of the arteries, {tail}with tails from the smaller branches, removed at endarterectomy.",
   "lib:images/kirklin-5e/fig-25.5.jpg", "Kirklin/Barratt-Boyes Cardiac Surgery, 5th ed., Fig. 25.5",
   [M("ring", "sp", x=0.22, y=0.45, r=0.13, label="Fibrous cast of the artery", tone="hl", side="top"),
    M("pointer", "tail", x=0.73, y=0.84, label="Tails from segmental branches", side="top")]),
 P("Found late",
   "{a}Many patients recall no embolism at all, {b}so the disease is found late. {c}The screening test is a ventilation-perfusion scan.",
   [I("a", "Often no history of embolism"), I("b", "Breathlessness on exertion, diagnosed late"),
    I("c", "Screen with a V/Q scan", "A normal scan practically rules CTEPH out", "good", "check")]),
 R("Take home. {a}Most emboli dissolve; a few organise. {answer}3 to 5 percent of patients with acute embolism develop CTEPH.",
   [("a", "Most emboli **dissolve**; a few **organise** into scar")],
   "D · **3 to 5%** of acute PE go on to CTEPH"),
])
