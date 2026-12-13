from sb import *
from atlas import *

ppl = "".join(person(110 + i * 86, 930, f"p{i}", "mix" if i < 7 else "neu", 140) for i in range(10))
svg = SVG("0 40 1000 920", DEFS + f"""
  <g id="duct">{tube("M470 560 C540 524 600 470 640 410", 44, "mix")}</g>
  <g id="dao">{tube("M648 392 C700 340 760 310 830 296", 24, "art", cap="round")}{tube("M646 372 L656 700", 54, "art", cap="round")}</g>
  {tube("M372 352 L336 130 M388 352 L450 130", 24, "art", cap="round")}{tube("M420 700 C420 600 412 520 396 450 C388 410 382 376 376 336", 58, "art", cap="round")}
  <path id="gap" d="M416 330 C480 284 580 300 636 352" fill="none" stroke="#767D86" stroke-width="5" stroke-dasharray="10 10"/>
  <circle id="r1" cx="500" cy="388" r="62" fill="none" stroke="#E8472A" stroke-width="7"/>
  <circle id="r2" cx="420" cy="680" r="58" fill="none" stroke="#E8472A" stroke-width="7"/>
  {lab("l-g", 60, 250, ["Interrupted", "aortic arch"], cls="bad")}
  {lab("l-j", 60, 250, ["Repair: the two", "ends are joined"], cls="good")}
  {lab("l-1", 690, 470, ["the arch can", "narrow again"], cls="hl")}
  {lab("l-2", 60, 600, ["subaortic", "obstruction:", "about 1 in 4"], cls="hl")}
  <g id="row">{ppl}</g>
  {lab("l-5", 60, 768, ["at five years: about 7 of 10"], cls="good")}
""")

save(379, "Interrupted aortic arch", "79.5", [
 Q("The question. Which is correct regarding outcomes after repair of interrupted aortic arch?",
   "Which is correct regarding **outcomes after repair of IAA**?"),
 A("The correct answer is {reveal}C. {state}Five-year survival is about seventy percent.",
   ["Hospital mortality is about 15 percent", "Coexistent anomalies have little effect on risk", "Five-year survival is about 70 percent",
    "Patients with a direct arch anastomosis have a low incidence of late obstruction", "Subaortic obstruction occurs in nearly 75 percent of patients at 3 years"], 2,
   "After IAA repair, five-year survival is about **70%**."),
 DIV,
 D("After the repair",
   "{g}In an interrupted arch, the descending aorta is fed only by the ductus. {j}Repair joins the two ends of the aorta. Early mortality has fallen. {o}But the arch can narrow again, after any technique, {s}and obstruction under the aortic valve develops in about a quarter of patients. {f}With the associated heart defects, that leaves about seven of ten children alive at five years.",
   svg,
   [show("#l-g", "g", note="Interrupted aortic arch: the lower body depends on the ductus."), pulse("#gap", at=0.2, times=2, scale=1.03),
    hide("#duct, #gap", "j", dur=0.5, note="Direct anastomosis of the descending to the ascending aorta."), to("#dao", at=0.5, rotation=-24, svgOrigin="656 700", dur=1.8, ease="power1.inOut"), hide("#l-g", dur=0.2), show("#l-j", at=0.4),
    show("#r1", "o", pop=True, note="Late arch obstruction is common, whatever the technique."), show("#l-1", at=0.3),
    show("#r2", "s", pop=True, note="Left ventricular outflow obstruction: about a quarter of patients."), show("#l-2", at=0.3),
    show("#row", "f", dur=0.6, note="Five-year survival is about 70 percent."), to("#p7, #p8, #p9", at=1.6, opacity=0.25, dur=1.0), show("#l-5", at=2.0)],
   hidden=["#r1", "#r2", "#row", "#l-g", "#l-j", "#l-1", "#l-2", "#l-5"]),
 NUM("Five-year survival", "{n}About seventy percent. Associated anomalies set most of the risk.", "n", "≈70", unit="%", caption="alive five years after repair", sub="limited mostly by associated anomalies"),
 R("Take home. {a}The arch is repaired, but obstruction can return. {answer}Five-year survival is about seventy percent.",
   [("a", "Late **reintervention** is common")],
   "C · **Five-year survival ≈ 70%**"),
])
