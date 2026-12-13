from sb import *
from atlas import *

V = lambda i, x, y, r, t, c: f'<g id="{i}"><circle cx="{x}" cy="{y}" r="{r}" fill="#FBF9F4" stroke="{c}" stroke-width="9"/><text class="s" x="{x}" y="{y + 10}" text-anchor="middle">{t}</text></g>'
CAL = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F4EFD9" stroke="#9A8F6A" stroke-width="3"/>' for x, y, r in ((480, 420, 14), (520, 450, 12), (450, 470, 12)))
svg = SVG("60 80 1220 820", V("pv", 520, 230, 80, "pulmonary", "#2D6CB0") + V("av", 490, 440, 90, "aortic", "#C0392B") + V("mv", 680, 620, 110, "mitral", "#C0392B") + V("tv", 320, 620, 110, "tricuspid", "#2D6CB0") + f"""
  <g id="cal">{CAL}</g>
  <text class="s" x="120" y="140">front</text><path d="M140 160 L140 260" stroke="#8F8A80" stroke-width="5" marker-end=""/>
  {lab("l-p", 760, 200, ["the pulmonary valve is", "the most anterior"], (600, 230), "good")}
  {lab("l-a", 820, 420, ["the aortic valve: stenosis", "is its commonest lesion"], (580, 440), "good")}
""")

save(127, "Facts about valve disease", "127", [
 Q("The question. Which statements about valvular heart disease are true?", "**Valve disease**: which are true?"),
 A("The answers are {reveal}C and D. {state}Stenosis is the commonest aortic lesion, and rheumatic disease the commonest cause of valve dysfunction.",
   ["Mitral stenosis is the commonest lesion", "The aortic valve is the most anterior", "Stenosis: commonest aortic lesion", "Rheumatic disease: commonest cause"], [2, 3], "**C** and **D**."),
 DIV,
 D("The four valves from above",
   "{p}Seen from above, with the atria removed, the pulmonary valve sits most anterior, in front of and a little to the left of the aortic valve. {a}The commonest lesion of the aortic valve is stenosis, often from calcification of a bicuspid or an ageing valve.",
   svg,
   [show("#pv", "p", pop=True), show("#av", at=0.2, pop=True), show("#mv", at=0.4, pop=True), show("#tv", at=0.6, pop=True), pulse("#pv", at=1.0, times=2, scale=1.06, note="The pulmonary valve is the most anterior."), show("#l-p", at=1.0),
    show("#cal", "a", dur=0.8, note="Aortic stenosis: the commonest aortic lesion."), show("#l-a", at=0.6)],
   hidden=["#pv", "#av", "#mv", "#tv", "#cal", "#l-p", "#l-a"]),
 P("The commonest cause",
   "{r}In the book, rheumatic heart disease is the commonest cause of valve dysfunction, and it still is worldwide. {m}But mitral stenosis is not the commonest valve lesion overall.",
   [I("r", "Rheumatic heart disease", "commonest cause", "good"), I("m", "Mitral stenosis", "not the commonest lesion", "bad")]),
 R("Take home. {a}Aortic stenosis is the aortic lesion; rheumatic disease, the cause. {answer}C and D.",
   [("a", "**Rheumatic**; aortic **stenosis**")],
   "C, D"),
])
