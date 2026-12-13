from sb import *
from atlas import *

ROD = lambda i, x, y, rot: f'<g id="{i}"><g transform="rotate({rot} {x} {y})"><path d="M{x - 50} {y} L{x + 50} {y}" stroke="#C3952E" stroke-width="16" stroke-linecap="round"/><circle cx="{x - 50}" cy="{y}" r="14" fill="#E6B94F" stroke="#9A7420" stroke-width="3"/><circle cx="{x + 50}" cy="{y}" r="14" fill="#E6B94F" stroke="#9A7420" stroke-width="3"/><circle cx="{x}" cy="{y}" r="12" fill="#E6B94F" stroke="#9A7420" stroke-width="3"/></g></g>'
ALB = lambda i, x, y: f'<circle id="{i}" cx="{x}" cy="{y}" r="18" fill="#AEBBEC" stroke="#3F4D94" stroke-width="3"/>'
rods = [(200, 300, 30), (420, 260, -50), (640, 330, 70), (820, 280, -20)]
albs = [(300, 420), (520, 400), (720, 450), (880, 400), (140, 470)]
svg = SVG("40 140 920 720", DEFS + f"""
  <rect x="60" y="200" width="880" height="420" fill="#F7DAD3" opacity=".6"/>
  <rect x="60" y="620" width="880" height="80" fill="#CBD0D5" stroke="#767D86" stroke-width="4"/><text class="s" x="500" y="672" text-anchor="middle">bypass tubing: not endothelium</text>
  {"".join(ROD(f"f{i}", x, y, r) for i, (x, y, r) in enumerate(rods))}{"".join(ALB(f"a{i}", x, y) for i, (x, y) in enumerate(albs))}
  {lab("l-f", 60, 790, ["fibrinogen sticks first, and changes shape"], cls="hl")}
  {lab("l-a", 60, 830, ["others follow, albumin among them; in time they are replaced"], cls="s")}
""")
land = [to(f"#f{i}", "f" if i == 0 else None, at=None if i == 0 else 0.2 + i * 0.25, y=590 - y, rotation=-r, svgOrigin=f"{x} {y}", dur=1.2, ease="power2.in") for i, (x, y, r) in enumerate(rods)]

save(64, "Cardiopulmonary bypass", "64", [
 Q("The question. Of all the plasma proteins, which is the first to be adsorbed onto the cardiopulmonary bypass circuit?",
   "Which plasma protein is **first adsorbed** onto the bypass circuit?"),
 A("The correct answer is {reveal}C. {state}Fibrinogen.",
   ["Albumin", "Factor 8", "Fibrinogen", "Plasmin", "Protein C"], 2,
   "**Fibrinogen** sticks first."),
 DIV,
 D("The first layer",
   "{b}When blood meets a surface that is not endothelium, such as bypass tubing, plasma proteins cover it at once. {f}Fibrinogen is the first to stick, and it rapidly changes shape on the surface. {o}Other proteins, albumin among them, follow, depending on their concentration and on the material. With time, the first ones are replaced.",
   svg,
   [pulse("#f0, #f1, #f2, #f3", "b", times=2, scale=1.05, note="Blood contact with a foreign surface: instant protein adsorption."),
    *land, show("#l-f", at=1.2), pulse("#f0, #f1, #f2, #f3", at=1.8, times=2, scale=1.08),
    to("#a0, #a1, #a2, #a3, #a4", "o", y=150, dur=1.4, ease="power2.in", stagger=0.15, note="Adsorption depends on plasma concentration and surface activity."), show("#l-a", at=0.8)],
   hidden=["#l-f", "#l-a"]),
 P("Why it matters",
   "{a}The protein layer, not the plastic, is what blood then meets. {b}Changed fibrinogen draws platelets, and starts the inflammatory and clotting response to bypass.",
   [I("a", "Blood meets a **protein layer**"), I("b", "Altered fibrinogen → **platelets**, inflammation", tone="bad", icon="alert")]),
 R("Take home. {a}The circuit is coated within seconds. {answer}Fibrinogen is the first protein adsorbed.",
   [("a", "First on the plastic: **fibrinogen**")],
   "C · **Fibrinogen**"),
])
