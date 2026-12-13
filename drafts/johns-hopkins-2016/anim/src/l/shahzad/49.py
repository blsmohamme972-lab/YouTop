from sb import *
from atlas import *

row = lambda p, y, sh: "".join(person(130 + i * 80, y, f"{p}{i}", sh, 140) for i in range(10))
svg = SVG("0 100 1000 860", DEFS + f"""
  <g id="ra">{row("a", 420, "ven")}</g><g id="rb">{row("b", 760, "mix")}</g>
  {lab("t-a", 60, 200, ["Standard therapy"], cls="")}{lab("t-b", 60, 540, ["TAVI"], cls="")}
  {lab("d-a", 60, 470, ["dead at one year: 51%"], cls="bad")}{lab("d-b", 60, 810, ["dead at one year: 31%"], cls="good")}
  {lab("l-v", 60, 900, ["the new valve: no stenosis, no leak at one year"], cls="good")}
""")

save(49, "Transcatheter valves", "49", [
 Q("The question. Which statement about the PARTNER trial, of transcatheter valves in patients unsuitable for surgery, is correct?",
   "Which is correct about the **PARTNER** trial?"),
 A("The correct answer is {reveal}E. {state}In the year after TAVI, there was no deterioration in the functioning of the bioprosthetic valve.",
   ["It recruited 250 patients", "The primary end point was paravalvular leak", "Death at 1 year was the same in the two groups",
    "NYHA III-IV symptoms at 1 year were the same", "In the year after TAVI, the bioprosthetic valve did not deteriorate"], 4,
   "At one year, the **valve did not deteriorate**."),
 DIV,
 D("Ten patients each",
   "{s}Three hundred and fifty-eight patients judged unfit for surgery were randomised. Standard therapy, including balloon valvuloplasty: half were dead within a year. {t}With a transcatheter valve, under a third. {v}And the new valve held: no stenosis and no leak developed over that year.",
   svg,
   [show("#t-a", "s", note="Primary end point: death from any cause."), show("#ra", at=0.3, dur=0.6), to("#a5, #a6, #a7, #a8, #a9", at=1.4, opacity=0.2, dur=1.0), show("#d-a", at=1.6),
    show("#t-b", "t"), show("#rb", at=0.3, dur=0.6), to("#b7, #b8, #b9", at=1.4, opacity=0.2, dur=1.0, note="One-year mortality 30.7% versus 50.7%."), show("#d-b", at=1.6),
    show("#l-v", "v", note="No deterioration of the bioprosthesis on echocardiography at 1 year.")],
   hidden=["#ra", "#rb", "#t-a", "#t-b", "#d-a", "#d-b", "#l-v"]),
 TB("At one year, and the price", "{a}Death and symptoms both fell with TAVI. {b}The price, at thirty days, was more major strokes and vascular complications.",
    ["Outcome", "TAVI", "Standard"],
    [ROW(["Death, 1 year", "30.7%", "50.7%"], "a"), ROW(["NYHA III-IV, 1 year", "25.2%", "58.0%"], "a"), ROW(["Major stroke, 30 days", "5.0%", "1.1%"], "b"), ROW(["Major vascular, 30 days", "16.2%", "1.1%"], "b")]),
 R("Take home. {a}TAVI saved lives in patients unfit for surgery. {answer}In the year after TAVI, the bioprosthetic valve did not deteriorate.",
   [("a", "358 patients; death **31%** vs **51%**")],
   "E · **No valve deterioration** at 1 year"),
])
