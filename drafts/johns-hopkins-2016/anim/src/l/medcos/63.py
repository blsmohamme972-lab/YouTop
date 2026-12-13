from sb import *
from atlas import *

ANE = lambda i, x, y, r: f'<g id="{i}"><circle cx="{x}" cy="{y}" r="{r}" fill="#D9584A" stroke="#8C2B21" stroke-width="4"/><circle cx="{x - r * .3:.0f}" cy="{y - r * .3:.0f}" r="{r * .3:.0f}" fill="#F08A7B" opacity=".7"/></g>'
svg = SVG("-60 30 1420 900", ext() + ANE("a1", 652, 540, 30) + ANE("a2", 420, 540, 26) + f"""
  <g id="bag"><rect x="980" y="120" width="150" height="190" rx="24" fill="#F2EFE9" stroke="#8F8A80" stroke-width="4"/><rect x="992" y="180" width="126" height="118" rx="14" fill="#E6DCEC"/><path d="M1055 310 L1055 400 C1055 460 900 470 820 470" fill="none" stroke="#8F8A80" stroke-width="5"/>
    <text class="s" x="1055" y="160" text-anchor="middle">IV gamma</text><text class="s" x="1055" y="350" text-anchor="middle">globulin</text></g>
  {lab("l-v", 910, 520, ["a vasculitis of young", "children: coronary", "aneurysms"], (652, 540), "bad")}
  {lab("l-g", 910, 720, ["given early: shorter", "illness, far fewer", "giant aneurysms"], cls="good")}
""")

save(63, "Kawasaki disease: the treatment", "63", [
 Q("The question. What is the most effective medical therapy to relieve Kawasaki disease and prevent giant coronary aneurysms?", "**Kawasaki disease**: what prevents giant coronary aneurysms?"),
 A("The answer is {reveal}D. {state}Gamma globulin.", ["Antibiotics", "Antiviral agents", "Aspirin", "Gamma globulin", "Glucocorticoids"], 3, "**Gamma globulin**."),
 DIV,
 D("Calm the arteries",
   "{v}Kawasaki disease is an acute vasculitis of young children. It can balloon the coronary arteries into aneurysms. {g}Intravenous gamma globulin, given early, shortens the fever and the illness, {s}and greatly reduces the risk of giant aneurysms.",
   svg,
   [show("#a1", "v", pop=True), show("#a2", at=0.3, pop=True, note="Coronary artery aneurysms in Kawasaki disease."), pulse("#a1", at=0.6, times=2, scale=1.1), show("#l-v", at=0.6),
    show("#bag", "g", dur=0.8, note="Early intravenous gamma globulin."),
    to("#a1", "s", scale=0.4, svgOrigin="652 540", dur=1.4, note="Far fewer giant aneurysms."), to("#a2", at=0.0, scale=0.4, svgOrigin="420 540", dur=1.4), show("#l-g", at=0.8)],
   hidden=["#a1", "#a2", "#bag", "#l-v", "#l-g"]),
 WN("{c}Aspirin is given with it, but alone it does not prevent aneurysms. {a}Antibiotics and antivirals do nothing. {e}Steroids are not the standard first treatment.",
    [W("c", "Aspirin", "Given **with** it; alone, no protection."), W("a", "Antibiotics, antivirals", "**No** effect."), W("e", "Glucocorticoids", "Not **first-line**.")]),
 R("Take home. {a}Early gamma globulin protects the coronaries. {answer}Gamma globulin.",
   [("a", "**IVIG early**, with aspirin")],
   "D · **Gamma globulin**"),
])
