from sb import *

Yc = lambda x, s: 400 + s * 0.37 * (x - 90)
grid = "".join(f'<rect class="sysA" style="fill-opacity:.3" x="{390 + 80 * i}" y="{650 + 80 * j}" width="80" height="80"/>' for i in range(2) for j in range(2))
svg = SVG("0 0 900 900", f"""
  <path id="cone" class="sysA" style="fill-opacity:.28;stroke:none" d="M90 400 L820 {Yc(820, -1):.0f} L820 {Yc(820, 1):.0f} Z"/>
  <circle class="accent" cx="90" cy="400" r="26"/><text class="s" x="90" y="350" text-anchor="middle">source</text>
  <path id="s1" class="ln-sysA" stroke-width="8" d="M310 {Yc(310, -1):.0f} L310 {Yc(310, 1):.0f}"/>
  <path id="s2" class="ln-sysA" stroke-width="8" d="M530 {Yc(530, -1):.0f} L530 {Yc(530, 1):.0f} M516 400 L544 400"/>
  <g id="op"><circle class="sysC" cx="310" cy="352" r="24"/><rect class="sysC" x="286" y="382" width="48" height="96" rx="14"/></g>
  <g id="g1"><rect class="sysA" x="170" y="690" width="80" height="80"/><text class="s" x="210" y="806" text-anchor="middle">at 1 m</text></g>
  <g id="g2">{grid}<text class="s" x="470" y="846" text-anchor="middle">at 2 m</text></g>
  <g id="l-4"><text x="600" y="716">the same rays,</text><text x="600" y="756">4 times the area</text></g>
  <text id="l-q" class="bad big" x="450" y="110" text-anchor="middle">Twice as far: a quarter of the dose</text>
""")

save(271, "Radiation safety", "55.1", [
 Q("The question. Which of the following statements about radiation is true?",
   "Which of the following statements about **radiation exposure** is true?"),
 A("The correct answer is {reveal}D. {state}The maximum whole body radiation dose for staff is 5 rems per year.",
   ["A malignancy can occur after a certain threshold of radiation is exceeded", "If the operator stands twice as far from the source, exposure decreases by half",
    "Pregnant lab personnel must not be exposed to fluoroscopy", "The maximum amount of whole body radiation dose per year is 5 rems",
    "The maximum amount of whole body radiation dose per lifetime is 100 rems"], 3,
   "The occupational whole body limit is **5 rems per year** (50 mSv)."),
 DIV,
 D("Step back",
   "{s}Radiation spreads from its source like a cone. At one metre, a bundle of rays falls on one square. {d}Step back to two metres. The same rays now spread twice as wide and twice as tall: over four squares. {q}So the dose falls to a quarter, not to a half.",
   svg,
   [show("#cone", "s", dur=0.8, note="The beam spreads as it travels."), show("#op", at=0.3), drw("#s1", at=0.8, dur=0.4), show("#g1", at=1.2),
    to("#op", "d", x=220, dur=1.2, ease="power2.inOut", note="Inverse square law: dose falls with the square of the distance."), drw("#s2", at=1.0, dur=0.5), show("#g2", at=1.4), show("#l-4", at=2.0),
    show("#l-q", "q", note="Distance is the cheapest protection.")]),
 TB("The other statements, corrected",
    "{a}Cancer has no threshold: any dose adds risk. {b}Pregnant staff may work, with a second badge at the waist; the fetus is allowed half a rem. {c}The lifetime limit is one rem for each year of age.",
    ["Subject", "The rule"],
    [ROW(["Whole body, each year", "{+5 rems+}"], None, True), ROW(["Cancer risk", "No threshold"], "a"), ROW(["Pregnancy", "Fetus: 0.5 rem in all"], "b"), ROW(["Lifetime", "1 rem x age in years"], "c")]),
 R("Take home. {a}Any dose counts, so keep your distance. {answer}The whole body limit is 5 rems per year.",
   [("a", "No safe threshold: **distance, shielding, time**")],
   "D · **5 rems per year**"),
])
