from sb import *
from atlas import *

svg = SVG("-440 40 1600 1010", heart() + conduction() + f"""
  <g id="fib">{"".join(f'<path d="M{x} {y} l18 -10 l-6 22 l18 -8" fill="none" stroke="#6F6A60" stroke-width="4"/>' for x, y in ((470, 500), (500, 600), (470, 690), (520, 760), (420, 640)))}</g>
  <path id="blk" d="M470 480 L526 520 M526 480 L470 520" stroke="#C0392B" stroke-width="10" stroke-linecap="round"/>
  {lab("l-a", -420, 300, ["with age, the conduction", "system scars and", "degenerates (Lenegre, Lev)"], (500, 600), "bad")}
  {lab("l-b", -420, 560, ["complete heart block"], (498, 500), "bad")}
  {lab("l-i", -420, 760, ["after inferior infarction:", "less common, often", "temporary"], cls="")}
""")

save(87, "Why adults get heart block", "87", [
 Q("The question. In adults, what is the most common cause of acquired complete heart block?", "Adults: commonest cause of **acquired complete heart block**?"),
 A("The answer is {reveal}B. {state}Sclerodegenerative disease.", ["Ischaemic heart disease", "Sclerodegenerative disease", "Trauma", "Cardiomegaly"], 1, "**Sclerodegenerative disease**."),
 DIV,
 D("Wiring that wears out",
   "{a}With age, the conduction system can scar and degenerate, the disease described by Lenegre and Lev. {b}When both bundles fail, the block is complete. This is the commonest cause in adults. {i}Ischaemic heart disease is less common, and after an inferior infarction the block is often temporary.",
   svg,
   [show("#fib", "a", dur=1.0, note="Idiopathic sclerosis and degeneration."), to("#c-lbb", at=0.6, attr={"stroke": "#B9B2A6"}, dur=1.0), to("#c-rbb", at=0.6, attr={"stroke": "#B9B2A6"}, dur=1.0), show("#l-a", at=0.6),
    show("#blk", "b", pop=True, note="Complete heart block."), show("#l-b", at=0.4),
    show("#l-i", "i", at=0.2, note="Ischaemic block: less common, often transient.")],
   hidden=["#fib", "#blk", "#l-a", "#l-b", "#l-i"]),
 WN("{a}Ischaemic disease causes fewer cases. {c}Trauma and cardiac enlargement are rare causes. In children, by contrast, complete block is usually congenital, or follows heart surgery.",
    [W("a", "Ischaemic heart disease", "**Less** common."), W("c", "Trauma, cardiomegaly", "**Rare**.")]),
 R("Take home. {a}In adults, the wiring wears out with age. {answer}Sclerodegenerative disease.",
   [("a", "**Lenegre-Lev** degeneration")],
   "B · **Sclerodegenerative**"),
])
