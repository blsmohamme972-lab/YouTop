from sb import *

cells = "".join(f'<circle class="cl sysA" cx="{500 + 32 * i}" cy="414" r="11"/>' for i in range(10))
svg = SVG("0 0 900 860", f"""
  <text class="mono" x="60" y="90">THE INFARCT ARTERY</text>
  <rect class="muscle" x="60" y="452" width="780" height="250"/><rect class="neutral" x="470" y="452" width="370" height="250"/>
  <text class="s" x="655" y="684" text-anchor="middle">infarct</text><text class="s" x="265" y="684" text-anchor="middle">healthy muscle</text>
  <rect class="red" x="60" y="300" width="780" height="130" opacity=".85"/>
  <path class="ln-neutral" style="stroke:#99675F" stroke-width="16" d="M60 300 L840 300 M60 430 L840 430"/>
  <path id="cath" class="ln-neutral" style="stroke:#5C6068" stroke-width="10" d="M60 365 L400 365"/>
  <ellipse id="bal" class="sysC" cx="330" cy="365" rx="62" ry="12"/>
  <path id="inf" fill="none" stroke="none" d="M410 365 L820 365"/>
  {cells}
  <g id="l-b"><text class="s" x="330" y="236" text-anchor="middle">balloon up: flow stops,</text><text class="s" x="330" y="268" text-anchor="middle">the cells stay</text></g>
  <text id="l-m" class="good" x="450" y="790" text-anchor="middle">the cells cross into the damaged muscle</text>
""")

save(265, "Cell therapy for heart failure", "53.5", [
 Q("The question. Which cell delivery technique has been used most often in clinical trials of stem cell delivery to the heart?",
   "Which **cell delivery technique** has been used **most often** in clinical trials?"),
 A("The correct answer is {reveal}A: intracoronary infusion. {state}Most trials delivered the cells through a catheter in the coronary artery.",
   ["Intracoronary infusion", "Epicardial injection", "Intravenous infusion", "Endocardial injection", "Coronary sinus infusion"], 0,
   "**Intracoronary infusion** is the route used most often in cell therapy trials."),
 DIV,
 D("Through the artery",
   "{c}A balloon catheter is passed into the infarct artery, in an ordinary catheter laboratory. {b}The balloon is inflated for a few minutes, to stop the flow. {i}The cells are infused beyond it. {m}They stick to the vessel wall, and move into the damaged muscle.",
   svg,
   [drw("#cath", "c", dur=1.0, note="A balloon catheter in the infarct artery."), show("#bal", at=0.8),
    to("#bal", "b", attr={"ry": 58}, dur=0.8, ease="back.out(1.6)", note="Brief balloon inflations hold the cells in place."), show("#l-b", at=0.5),
    flow("#inf", "i", count=6, dur=1.6, color="#E6B94F", r=10, note="The cells are infused beyond the balloon."), show(".cl", at=1.2, stagger=0.08, pop=True),
    to(".cl", "m", y="random(70, 200)", dur=1.6, stagger=0.06, ease="power1.inOut", note="Adhesion to the wall, then migration into the infarct."),
    to("#bal", attr={"ry": 12}, dur=0.6), hide("#l-b", dur=0.3), show("#l-m", at=1.0)]),
 TB("The other routes",
    "{a}Injection into the muscle is the other main route: epicardial at open surgery, {b}or endocardial with a catheter needle. {c}Intravenous cells are trapped in the lungs. {d}The coronary sinus has rarely been used.",
    ["Route", "In practice"],
    [ROW(["Intracoronary infusion", "{+Most used+}"], None, True), ROW(["Epicardial injection", "At open surgery"], "a"), ROW(["Endocardial injection", "Catheter needle from inside"], "b"),
     ROW(["Intravenous infusion", "Cells trapped in the lungs"], "c"), ROW(["Coronary sinus infusion", "Rarely used"], "d")]),
 R("Take home. {a}Simple, and done in any catheter laboratory. {answer}Intracoronary infusion is the route used most often.",
   [("a", "A standard **catheter laboratory** is enough")],
   "A · **Intracoronary infusion**"),
])
