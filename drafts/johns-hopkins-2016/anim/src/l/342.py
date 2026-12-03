from sb import *
from atlas import *

PA = {1: ("M566 326 C480 290 300 310 152 332", "M566 326 C680 300 800 312 872 338"), 2: ("M452 344 C400 320 300 314 152 332", "M484 344 C600 306 800 312 872 338"),
      3: ("M412 330 C360 318 280 318 152 332", "M508 318 C640 296 800 312 872 338")}
fr = tube("M474 352 C510 346 540 338 566 326", 46, "ven", "mpa", cap="round") + tube(PA[1][0], 42, "ven", "rpa", cap="round") + tube(PA[1][1], 42, "ven", "lpa", cap="round")
bk = tube("M748 330 C600 296 300 312 152 332", 42, "ven", "rpa4", cap="round") + tube("M764 336 C800 330 840 334 872 338", 42, "ven", "lpa4", cap="round")
ty = lambda k, n, t1, t2: f'<g id="t{k}"><text class="big" x="-96" y="820">Type {n}</text><text class="s" x="-96" y="860">{t1}</text><text class="s" x="-96" y="892">{t2}</text></g>'
svg = SVG("-110 30 1030 900", f"""
  {ext("truncus", front=fr, back=bk)}
  <g id="l-t"><path class="lead" d="M410 250 L60 190"/><circle class="dot" cx="60" cy="190" r="5"/><text class="s" x="48" y="166" text-anchor="end">truncus: one</text><text class="s" x="48" y="198" text-anchor="end">great artery</text></g>
  {ty(1, "I", "a short pulmonary trunk,", "then two branches")}{ty(2, "II", "separate origins, close", "together, from the back")}
  {ty(3, "III", "origins from the sides,", "farther apart")}{ty(4, "IV", "from the descending aorta:", "the pseudotruncus")}
""")
mv = lambda k, cue, note: [to("#rpa path", cue, attr={"d": PA[k][0]}, dur=1.2, note=note), to("#lpa path", attr={"d": PA[k][1]}, dur=1.2)]

save(342, "Truncus arteriosus", "72.2", [
 Q("The question. Which is correct regarding the Collett and Edwards classification of truncus arteriosus?",
   "Which is correct in the **Collett and Edwards** classification of truncus arteriosus?"),
 A("The correct answer is {reveal}D. {state}Pulmonary arteries arising from the descending aorta are type four.",
   ["Left and right PAs from a single, short pulmonary trunk = type II", "Origins of left and right PAs along the posterior aspect = type III", "Origins of left and right PAs more lateral and separate = type IC",
    "PAs arise from the descending aorta = type IV", "Pseudotruncus = type III"], 3,
   "PAs from the **descending aorta** = type IV."),
 DIV,
 D("Where the arteries leave",
   "{one}Type one: a short pulmonary trunk leaves the truncus, and then divides. {two}Type two: the two arteries arise separately, but close together, from its back. {three}Type three: they arise from its sides, farther apart. {four}Type four: they come from the descending aorta.",
   svg,
   [show("#t1", "one", note="Type I: a short main pulmonary trunk from the truncus."), show("#l-t", at=0.3), pulse("#mpa", at=0.6),
    hide("#t1", "two", dur=0.3), hide("#mpa", dur=0.5)] + mv(2, None, "Type II: separate, close origins from the back of the truncus.") + [show("#t2", at=0.4),
    hide("#t2", "three", dur=0.3)] + mv(3, None, "Type III: origins from the sides, farther apart.") + [show("#t3", at=0.4),
    hide("#t3", "four", dur=0.3), hide("#rpa, #lpa", dur=0.6, note="Type IV: the arteries arise from the descending aorta."), show("#rpa4, #lpa4", at=0.4, dur=0.8), show("#t4", at=0.6)],
   hidden=["#rpa4", "#lpa4", "#l-t", "#t1", "#t2", "#t3", "#t4"]),
 P("Type four today",
   "{a}Type four was called the pseudotruncus. {b}Today it is regarded as pulmonary atresia with a septal defect and collaterals, not as truncus at all.",
   [I("a", "Type IV = the **pseudotruncus**"), I("b", "Now classed as **PA-VSD with MAPCAs**")]),
 R("Take home. {a}One, a short trunk; two, the back; three, the sides. {answer}Pulmonary arteries from the descending aorta are type four.",
   [("a", "I short trunk · II posterior, close · III lateral, apart")],
   "D · **Descending aorta = type IV**"),
])
