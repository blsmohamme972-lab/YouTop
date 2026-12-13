from sb import *
from atlas import *
from parts import badge

J = {40: 100, 45: 114, 50: 128, 55: 142}
RD = {k: root_d(450, 640, 78, max(128, j + 8), j) for k, j in J.items()}
num = "".join(f'<text id="n{k}" x="450" y="292" text-anchor="middle" style="font-size:52px;font-weight:700;fill:#25282D">{k / 10:.1f} cm</text>' for k in J)
svg = SVG("-60 80 960 860", DEFS + root() + f"""
  <g id="cal"><path d="M366 330 L534 330 M366 310 L366 350 M534 310 L534 350" stroke="#25282D" stroke-width="6" fill="none"/></g>{num}
  {badge("b40", -40, 200, "Loeys-Dietz · 4.0", "#8E5C80")}{badge("b45", -40, 270, "bicuspid valve · 4.5", "#2D6CB0")}{badge("b50", -40, 340, "Marfan · 5.0", "#C98A1B")}{badge("b55", -40, 410, "no disorder · 5.5", "#2F7D5B")}
  {lab("l-a", 620, 200, ["ascending aorta:", "its diameter"], cls="")}
""")
def step(k, cue, note, prev=None):
    j = J[k]; o = [to("#root path", cue, attr={"d": RD[k]}, dur=1.2, ease="power1.inOut", note=note), to("#cal", scaleX=j / 84, svgOrigin="450 330", dur=1.2, ease="power1.inOut"),
                  to("#rootlc", x=max(128, j + 8) - 128, dur=1.2), to("#rootrc", x=128 - max(128, j + 8), dur=1.2), show(f"#n{k}", at=0.6), show(f"#b{k}", at=0.8, pop=True)]
    if prev: o.insert(1, hide(f"#n{prev}", dur=0.2))
    return o

save(164, "Aortic root surgery", "33.4", [
 Q("The question. Which dimension is correct for consideration of surgery to replace the ascending aorta?",
   "Which dimension is correct for **replacing the ascending aorta**?"),
 A("The correct answer is {reveal}E. {state}All of the above.",
   ["No connective tissue disorder: 5.5 cm", "Marfan syndrome: 5.0 cm", "Bicuspid aortic valve: 4.5 cm", "Loeys-Dietz syndrome: 4.0 cm", "All of the above"], 4,
   "Four patients, four thresholds: **all correct**."),
 DIV,
 D("The weaker the wall, the smaller the number",
   "{a}The ascending aorta is replaced when its diameter passes a threshold, and the threshold depends on the wall. {l}In Loeys-Dietz syndrome, the aorta dissects while still small: 4 centimetres. {b}With a bicuspid aortic valve: 4.5, above all when the valve is being operated on. {m}In Marfan syndrome: 5 centimetres. {n}With no connective tissue disorder: 5.5.",
   svg,
   [show("#cal", "a", note="Surgery is considered at a diameter that depends on the patient."), show("#l-a", at=0.2)]
   + step(40, "l", "Loeys-Dietz syndrome: about 4.0 cm.") + step(45, "b", "Bicuspid aortic valve: 4.5 cm.", 40) + step(50, "m", "Marfan syndrome: 5.0 cm.", 45) + step(55, "n", "No connective tissue disorder: 5.5 cm.", 50),
   hidden=["#cal", "#n40", "#n45", "#n50", "#n55", "#b40", "#b45", "#b50", "#b55", "#l-a"]),
 TB("The four thresholds",
    "{a}Loeys-Dietz: 4. {b}Bicuspid valve: 4.5. {c}Marfan: 5. {d}No disorder: 5.5 centimetres.",
    ["Patient", "Diameter"],
    [ROW(["Loeys-Dietz syndrome", "4.0 cm"], "a"), ROW(["Bicuspid aortic valve", "4.5 cm"], "b"), ROW(["Marfan syndrome", "5.0 cm"], "c"), ROW(["No connective tissue disorder", "5.5 cm"], "d")]),
 R("Take home. {a}The weaker the wall, the earlier the operation. {answer}Every threshold listed is correct: all of the above.",
   [("a", "Weaker wall: **earlier** surgery")],
   "E · **All of the above**"),
])
