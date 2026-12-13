from sb import *
from atlas import *
from h4 import h4

svg = SVG("-200 30 1480 900", h4() + f"""
  <g id="veg"><circle cx="300" cy="560" r="20" fill="#E6D57A" stroke="#7A6520" stroke-width="3"/><circle cx="324" cy="580" r="13" fill="#E6D57A" stroke="#7A6520" stroke-width="3"/></g>
  <g id="lungs"><ellipse cx="-80" cy="260" rx="90" ry="150" fill="#F3D9D5" stroke="#C9A39C" stroke-width="4"/><ellipse cx="1120" cy="260" rx="90" ry="150" fill="#F3D9D5" stroke="#C9A39C" stroke-width="4"/></g>
  <g id="abs">{"".join(f'<circle cx="{x}" cy="{y}" r="16" fill="#C3952E" stroke="#7A5418" stroke-width="3"/>' for x, y in ((-90, 200), (-60, 320), (1110, 220), (1140, 330)))}</g>
  <path id="e1" d="M300 560 C260 400 120 300 -70 260" fill="none" stroke="none"/>
  <path id="e2" d="M300 560 C400 300 800 160 1110 240" fill="none" stroke="none"/>
  {lab("l-v", 130, 640, ["a vegetation on the", "tricuspid valve"], (300, 560), "bad", anchor="end")}
  {lab("l-a", 960, 520, ["septic emboli: abscesses", "in both lungs"], (1120, 330), "bad")}
""")

save(130, "Endocarditis in a drug user", "130", [
 Q("The question. A thirty-one-year-old drug user has fever and many abscesses in both lungs. Right-sided endocarditis is suspected. Which statement is true?", "**Right-sided endocarditis**, drug user: which is true?"),
 A("The answer is {reveal}A. {state}The book names gram-negative and fungal organisms.",
   ["Gram-negative and fungal organisms", "The pulmonary valve is most affected", "A negative echo excludes it", "An excised valve must be replaced"], 0, "**A**, by the book's key."),
 DIV,
 D("From the valve to the lungs",
   "{v}In an injecting drug user, endocarditis usually settles on the tricuspid valve. {a}Fragments of the vegetation break off and lodge in both lungs, as septic emboli and abscesses.",
   svg,
   [show("#veg", "v", pop=True, note="Tricuspid valve vegetation."), pulse("#veg", at=0.6, times=2, scale=1.15), show("#l-v", at=0.4),
    show("#lungs", "a", dur=0.4), flow("#e1", at=0.3, count=3, dur=1.4, color="#C3952E", r=9), flow("#e2", at=0.5, count=3, dur=1.6, color="#C3952E", r=9, note="Septic pulmonary emboli."), show("#abs", at=1.6, dur=0.6), show("#l-a", at=1.4)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#veg", "#lungs", "#abs", "#l-v", "#l-a"]),
 P("The organisms",
   "{b}The book's key gives gram-negative and fungal organisms. {s}In practice, Staphylococcus aureus is the commonest organism in drug users; gram-negatives and fungi are only more frequent than in other patients.",
   [I("b", "Book's key: gram-negative, fungal", "", ""), I("s", "Commonest today: Staph. aureus", "", "good")]),
 WN("{b}The tricuspid valve, not the pulmonary, is usually affected. {c}A negative echo does not exclude endocarditis. {d}An excised infected tricuspid valve need not be replaced at once.",
    [W("b", "Pulmonary valve", "**Tricuspid**."), W("c", "Negative echo excludes", "**Does not**."), W("d", "Must replace", "**Not** at once.")]),
 R("Take home. {a}Tricuspid vegetations shower the lungs. {answer}A, by the book's key.",
   [("a", "Drug users: **tricuspid**, lung emboli")],
   "A · **book's key**"),
])
