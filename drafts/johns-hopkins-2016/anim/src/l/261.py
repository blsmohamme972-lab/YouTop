from sb import *

dots = ""
for r in range(20):
    for c in range(30):
        i = r * 30 + c
        cls = "pp nw" if 1 <= i <= 50 else "pp"
        ident = ' id="tx"' if i == 0 else ""
        dots += f'<circle{ident} class="{cls} sysC" style="stroke:none" cx="{58.5 + c * 27:.1f}" cy="{150 + r * 27}" r="9.5"/>'
svg = SVG("0 0 900 900", f"""
  <text class="mono" x="450" y="80" text-anchor="middle">ONE DOT = 10,000 PEOPLE</text>
  {dots}
  <text id="l-a" class="big" x="450" y="740" text-anchor="middle">6,000,000 living with heart failure</text>
  <text id="l-b" class="hl" x="450" y="800" text-anchor="middle">500,000 new cases every year</text>
  <text id="l-c" class="bad" x="450" y="856" text-anchor="middle">a few thousand transplants a year: less than one dot</text>
""")

save(261, "Heart failure", "53.1", [
 Q("The question. How many Americans are estimated to have congestive heart failure?",
   "How many **Americans** are estimated to have **congestive heart failure**?"),
 A("The correct answer is {reveal}C: 6 million. {state}About 6 million Americans are living with congestive heart failure.",
   ["100,000", "500,000", "6,000,000", "10,000,000", "50,000,000"], 2,
   "About **6,000,000** Americans have congestive heart failure."),
 DIV,
 D("Six million",
   "{n}Let one dot stand for ten thousand people. Six hundred dots: 6 million Americans with heart failure. {y}Every year about half a million more are diagnosed. {t}And every year only a few thousand hearts are transplanted: less than a single dot.",
   svg,
   [show(".pp", "n", stagger=0.004, dur=0.3, note="600 dots of 10,000: about 6 million people."), show("#l-a", at=2.4),
    to(".nw", "y", fill="#E6B94F", dur=0.4, stagger=0.02, note="About 500,000 new cases each year."), show("#l-b", at=0.6),
    to("#tx", "t", fill="#E8472A", dur=0.4, note="Donor hearts: a few thousand a year."), pulse("#tx", times=3, scale=1.9), show("#l-c", at=0.4)]),
 P("Why the number matters",
   "{a}Heart failure is the leading cause of hospital admission over the age of 65. {b}Transplantation can reach only a tiny share. {c}That gap is why mechanical support and cell therapy are being developed.",
   [I("a", "Leading cause of **admission over 65**", icon="alert"), I("b", "Transplant reaches **very few**", tone="bad"),
    I("c", "Hence **mechanical support** and **cell therapy**", icon="check", tone="good")]),
 R("Take home. {a}Millions of patients, thousands of donor hearts. {answer}About 6 million Americans have congestive heart failure.",
   [("a", "**Millions** of patients, **thousands** of donor hearts")],
   "C · **6,000,000**"),
])
