from sb import *

X = [110, 280, 450, 620, 790]; BASE = 650; W_, H_ = 132, 104
KIND = {"R": ("sysC", "Old recipient"), "D": ("sysA", "Old donor"), "T": ("sysB", "Long ischaemia")}
cols = {"A": "", "B": "DT", "C": "RT", "D": "R", "E": "RDT"}
blocks = ""
for i, (L, ks) in enumerate(cols.items()):
    for j, k in enumerate(ks):
        y = BASE - (j + 1) * (H_ + 8)
        blocks += f'<g class="b{L}"><rect class="{KIND[k][0]}" x="{X[i] - W_ / 2:.0f}" y="{y}" width="{W_}" height="{H_}" rx="12"/><text x="{X[i]}" y="{y + 66}" text-anchor="middle" style="font-size:40px; fill:#25282D">{k}</text></g>'
    blocks += f'<text class="big" x="{X[i]}" y="{BASE + 62}" text-anchor="middle">{L}</text>'
legend = ""
for n, k in enumerate("RDT"):
    legend += f'<g id="lg{k}"><rect class="{KIND[k][0]}" x="{60 + n * 280}" y="60" width="64" height="64" rx="10"/><text x="{92 + n * 280}" y="105" text-anchor="middle" style="font-size:36px; fill:#25282D">{k}</text><text class="s" x="{136 + n * 280}" y="102">{KIND[k][1]}</text></g>'

svg = SVG("0 0 900 860", f"""
  {legend}
  <path class="axis" d="M30 {BASE} L870 {BASE}"/>
  <text id="zero" class="s" x="{X[0]}" y="{BASE - 30}" text-anchor="middle">none</text>
  {blocks}
  <rect id="ring" class="ln-accent" stroke-width="8" x="{X[4] - 82}" y="{BASE - 3 * (H_ + 8) - 14}" width="164" height="{3 * (H_ + 8) + 22}" rx="18"/>
  <text id="top" class="bad big" x="450" y="800" text-anchor="middle">E: all three, the highest mortality</text>
""")

save(247, "Heart transplantation", "50.2", [
 Q("The question. Which situation carries the highest potential operative mortality after heart transplantation?",
   "Which of these situations carries the **highest** potential **operative mortality**?"),
 A("The correct answer is {reveal}E. {state}An older recipient, an older donor heart and a long ischaemic time: three risks that add up.",
   ["Younger recipient, younger donor heart, short ischemic time", "Younger recipient, older donor heart, long ischemic time",
    "Older recipient, younger donor heart, long ischemic time", "Older recipient, younger donor heart, short ischemic time",
    "Older recipient, older donor heart, long ischemic time"], 4,
   "**Older recipient**, **older donor**, **long ischaemic time**: the risks add up."),
 DIV,
 D("Count the risks",
   "{r}Three things raise the operative risk of a heart transplant: an older recipient, {d}an older donor heart, {t}and a long ischaemic time. {b}Their effects add up, so count them in each option. {e}Only E carries all three.",
   svg,
   [show("#lgR", "r", pop=True, note="Each one is an independent risk factor."), show("#lgD", "d", pop=True), show("#lgT", "t", pop=True),
    show("#zero", "b", note="A: young, young, short. The lowest risk."), show(".bB", at=0.6, stagger=0.2, pop=True), show(".bC", at=1.3, stagger=0.2, pop=True), show(".bD", at=2.0, pop=True),
    show(".bE", "e", stagger=0.25, pop=True, note="Older hearts tolerate a long ischaemic time poorly."), drw("#ring", at=0.9, dur=0.7), show("#top", at=1.1)]),
 NUM("The clock on the donor heart", "{n}Ischaemic time is kept under about 4 hours. Beyond that, primary graft failure rises, and an older donor heart tolerates it least.",
     "n", "4", unit="hours", prefix="<", caption="Target ischaemic time for a donor heart", sub="Longer times matter most when the donor is older"),
 R("Take home. {a}Recipient age, donor age and ischaemic time each add risk. {answer}Old recipient, old donor, long ischaemia: the highest operative mortality.",
   [("a", "**Recipient age**, **donor age**, **ischaemic time**: they add up")],
   "E · **Older recipient, older donor, long ischaemic time**"),
])
