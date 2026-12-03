from sb import *
from atlas import *

ins, T = inset(heart("hlhs"), (130, 60, 760, 880), (-100, 190), 0.56)
def baby(x, y, col, out, i):
    return (f'<g class="bb {i}"><circle cx="{x}" cy="{y}" r="24" fill="{col}" stroke="{out}" stroke-width="3.5"/>'
            f'<path d="M{x - 30} {y + 86} C{x - 30} {y + 44} {x - 16} {y + 30} {x} {y + 30} C{x + 16} {y + 30} {x + 30} {y + 44} {x + 30} {y + 86} Z" fill="{col}" stroke="{out}" stroke-width="3.5" stroke-linejoin="round"/>'
            f'<circle cx="{x - 8}" cy="{y - 8}" r="7" fill="#fff" opacity=".45"/></g>')
BB = "".join(baby(440 + (k % 5) * 110, 250 + (k // 5) * 140, *(("#7F92D6", "#3F4D94", "boy") if k < 12 else ("#E6B94F", "#9A7420", "girl"))) for k in range(20))
svg = SVG("-120 170 1060 780", f"""
  {ins}
  <text class="mono" x="113" y="730" text-anchor="middle">HYPOPLASTIC LEFT HEART</text>
  {BB}
  <g id="l-b"><text class="big" x="440" y="850" style="fill:#3F4D94">12 boys</text></g>
  <g id="l-g"><text class="big" x="700" y="850" style="fill:#9A7420">8 girls</text></g>
  <g id="l-p"><text class="s" x="440" y="892">55 to 65 percent are boys</text></g>
""")

save(361, "Hypoplastic left heart syndrome", "76.2", [
 Q("The question. Which is correct regarding the epidemiology of hypoplastic left heart syndrome?",
   "Which is correct regarding the **epidemiology of HLHS**?"),
 A("The correct answer is {reveal}B. {state}There is a slight male predominance.",
   ["Responsible for nearly 50 percent of cardiac deaths during the first week of life", "There is a slight male predominance", "Up to 20 percent will have a chromosomal abnormality",
    "Williams syndrome is the most common associated syndrome lesion", "Recurrence rate is less than 1 percent for one affected sibling"], 1,
   "A slight **male** predominance."),
 DIV,
 D("Twenty babies with the syndrome",
   "{t}Take twenty babies born with a hypoplastic left heart. {b}About twelve of them are boys, {g}and eight are girls: {p}a slight male predominance, fifty five to sixty five percent.",
   svg,
   [show(".bb", "t", stagger=0.05, dur=0.3, note="Hypoplastic left heart syndrome: sex distribution."),
    pulse(".boy", "b", note="About 55 to 65 percent are boys."), show("#l-b", at=0.2), to(".girl", at=0.2, opacity=0.35, dur=0.4),
    to(".girl", "g", opacity=1, dur=0.4), to(".boy", opacity=0.35, dur=0.4), show("#l-g", at=0.2),
    to(".boy", "p", opacity=1, dur=0.4), show("#l-p")],
   hidden=[".bb", "#l-b", "#l-g", "#l-p"]),
 NUM("Before modern surgery", "{n}The syndrome caused about a quarter of all cardiac deaths in the first week of life: a quarter, not a half.",
     "n", "25", unit="%", caption="of cardiac deaths in the **first week** of life", sub="before staged palliation"),
 WN("{c}A chromosomal abnormality is found in about ten percent. {d}Turner syndrome, not Williams, is among the commonest. {e}And a sibling's risk is a few percent, not under one.",
    [W("c", 2, "Chromosomal abnormality: about **10 percent**"), W("d", 3, "**Turner** syndrome, not Williams"), W("e", 4, "Sibling recurrence: **a few percent**")]),
 R("Take home. {a}Out of twenty affected babies, twelve are boys. {answer}There is a slight male predominance.",
   [("a", "Boys: **55 to 65 percent**")],
   "B · **Slight male predominance**"),
])
