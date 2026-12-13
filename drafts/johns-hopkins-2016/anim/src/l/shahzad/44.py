from sb import *
from atlas import *
from parts import plaque, badge

svg = SVG("-220 30 1180 960", ext() + plaque("pm", 668, 700, 15) + plaque("pr", 336, 610, 15) + plaque("pp", 652, 516, 15) + f"""
  {badge("b-p", -200, 760, "PCI first", "#2F7D5B")}{badge("b-c", -200, 760, "CABG", "#C0392B")}
  {lab("l-1", -200, 120, ["1-2 vessels,", "LAD spared", "near its origin"], cls="good")}
  {lab("l-2", -200, 120, ["proximal LAD", "involved"], cls="bad")}
  {lab("l-3", -200, 330, ["also: left main,", "3 vessels,", "SYNTAX 33 or more"], cls="bad")}
""")

save(44, "CABG or PCI", "44", [
 Q("The question. In the European Society of Cardiology guidelines, which is the only indication where P C I is superior to C A B G?",
   "Per the ESC guidelines, where is **PCI superior** to CABG?"),
 A("The correct answer is {reveal}D. {state}Two-vessel disease without proximal L A D involvement.",
   ["Left main", "SYNTAX score ≥ 33", "SYNTAX score ≤ 32", "2-vessel disease with non-proximal LAD involvement", "SYNTAX score > 22"], 3,
   "1-2 vessels, **no proximal LAD**: PCI first."),
 DIV,
 D("Where the narrowing lies",
   "{n}Two vessels are narrowed, but the left anterior descending artery is spared near its origin. Here, P C I is the first choice. {p}Move one narrowing to the proximal L A D, and surgery is favoured. {s}Surgery also wins for left main disease, three-vessel disease, and complex disease with a SYNTAX score of thirty-three or more.",
   svg,
   [show("#pm, #pr", "n", pop=True, stagger=0.4, note="One- or two-vessel disease without proximal LAD involvement: PCI preferred."), show("#l-1", at=0.6), show("#b-p", at=1.4, pop=True),
    show("#pp", "p", pop=True, note="Proximal LAD involvement: CABG favoured."), pulse("#pp", at=0.6, times=3, scale=1.5), hide("#l-1, #b-p", dur=0.2), show("#l-2", at=0.4), show("#b-c", at=0.8, pop=True),
    show("#l-3", "s", note="Left main, three-vessel and SYNTAX ≥ 33: CABG.")],
   hidden=["#pm", "#pr", "#pp", "#b-p", "#b-c", "#l-1", "#l-2", "#l-3"]),
 TB("Who gets what", "{a}One or two vessels, proximal L A D spared: P C I. {b}Proximal L A D involved: surgery. {c}Left main or three vessels: surgery, above all with a SYNTAX of thirty-three or more.",
    ["Disease", "Favoured"],
    [ROW(["1-2 vessels, no proximal LAD", "**PCI**"], "a", hi=True), ROW(["1-2 vessels with proximal LAD", "CABG"], "b"), ROW(["Left main, 3 vessels, SYNTAX ≥ 33", "CABG"], "c")]),
 R("Take home. {a}Surgery wins almost everywhere. {answer}P C I is superior only in two-vessel disease without proximal L A D involvement.",
   [("a", "The exception: **no proximal LAD**")],
   "D · **2 vessels, non-proximal LAD**"),
])
