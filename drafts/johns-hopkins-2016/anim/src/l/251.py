from sb import *

dest = [("t", 110, "Transplant", "bridge to transplant", "sysB"), ("r", 270, "Recovery", "bridge to recovery", "sysB"), ("d", 430, "A decision", "bridge to bridge", "sysB"), ("x", 750, "Organ donation", "not a use", "accent")]
boxes = ""; bridges = ""
for k, y, name, sub, cls in dest:
    boxes += f'<g id="b-{k}"><rect class="panel" x="560" y="{y - 56}" width="310" height="112" rx="14"/><text x="715" y="{y - 4}" text-anchor="middle">{name}</text><text class="s" x="715" y="{y + 34}" text-anchor="middle">{sub}</text></g>'
    bridges += f'<path id="br-{k}" class="ln-{cls}" stroke-width="14" stroke-linecap="round" d="M250 430 C380 430 420 {y} 556 {y}"/>'
svg = SVG("0 0 900 860", f"""
  <text class="mono" x="150" y="210" text-anchor="middle">THE PATIENT</text>
  {bridges}
  <circle class="muscle" cx="150" cy="430" r="104"/>
  <circle class="metal" cx="150" cy="430" r="46"/><path class="line" d="M150 398 L150 462 M118 430 L182 430"/>
  <text class="s" x="150" y="256" text-anchor="middle">failing heart</text><text class="s" x="150" y="290" text-anchor="middle">on a pump</text>
  {boxes}
  <g id="b-dt"><rect class="sysA" x="40" y="660" width="330" height="112" rx="14"/><text x="205" y="712" text-anchor="middle">Destination therapy</text><text class="s" x="205" y="750" text-anchor="middle" style="fill:#25282D">the pump for life</text></g>
  <path id="br-dt" class="ln-sysA" stroke-width="14" stroke-linecap="round" d="M150 534 L150 656"/>
  <g id="cross"><path class="line" style="stroke:#25282D; stroke-width:10" d="M420 590 L480 650 M480 590 L420 650"/></g>
""")

save(251, "Mechanical circulatory support", "51.1", [
 Q("The question. Which is not a currently accepted use for mechanical circulatory support?",
   "Which is **not** a currently accepted use for **mechanical circulatory support**?"),
 A("The correct answer is {reveal}D: a bridge to donation. {state}A pump is never implanted to preserve a patient's organs for other people.",
   ["Bridge to transplant: support while awaiting a heart", "Destination therapy: lifelong support for end-stage heart failure",
    "Bridge to recovery: unload the heart after a reversible insult", "Bridge to donation: support while assessing organs for transplant",
    "Bridge to bridge: support before deciding on a permanent device"], 3,
   "**Bridge to donation** is not an accepted use of mechanical circulatory support."),
 DIV,
 D("Where each bridge leads",
   "{t}A pump can carry a patient to a transplant. {r}It can rest the heart until it recovers. {d}It can buy time to decide who is a candidate for a permanent device. {dt}Or it can stay for life: destination therapy. {x}Every one of these serves the patient. A bridge to donation would serve somebody else, and it is not an indication.",
   svg,
   [drw("#br-t", "t", dur=0.8, note="Bridge to transplant: perfusion kept up while waiting for a heart."), show("#b-t", at=0.5),
    drw("#br-r", "r", dur=0.8, note="Bridge to recovery: a reversible insult, such as myocarditis."), show("#b-r", at=0.5),
    drw("#br-d", "d", dur=0.8, note="Bridge to bridge: temporary support until candidacy is clear."), show("#b-d", at=0.5),
    drw("#br-dt", "dt", dur=0.6, note="Destination therapy: permanent, for those who cannot be transplanted."), show("#b-dt", at=0.4),
    drw("#br-x", "x", dur=0.8), show("#b-x", at=0.5), show("#cross", at=3.2, pop=True, note="Support is given only for the patient's own benefit.")]),
 TB("The accepted uses",
    "{a}Bridge to transplant and destination therapy are the two commonest. {b}Bridge to recovery and bridge to bridge use temporary devices.",
    ["Use", "Aim"],
    [ROW(["Bridge to transplant", "Keep the organs perfused until a heart comes"], "a"), ROW(["Destination therapy", "Permanent, when transplant is not possible"]),
     ROW(["Bridge to recovery", "Unload the heart while it heals"], "b"), ROW(["Bridge to bridge", "Time to decide on a permanent device"]),
     ROW(["Bridge to donation", "{-Not an indication-}"], None, True)]),
 R("Take home. {a}Transplant, recovery, decision, destination. {answer}A bridge to donation is not an accepted use.",
   [("a", "Four uses: **transplant, recovery, decision, destination**")],
   "D · **Bridge to donation** is not accepted"),
])
