from sb import *
from atlas import *
from parts import ecg

def jet(x0, y, w, n, h=60):
    k = w / n; d = f"M{x0} {y}"
    for i in range(n): d += f" l{k * .4:.1f} 0 l4 {h * .15:.0f} l4 {-h:.0f} l4 {h * 1.1:.0f} l4 {-h * .25:.0f} q{k * .2:.1f} {-h * .3:.0f} {k * .4 - 16:.1f} 0"
    return d
svg = SVG("-190 30 1120 960", heart() + f"""
  <circle id="foc" cx="430" cy="560" r="20" fill="#E8B23A" stroke="#7A5A10" stroke-width="4"/>
  <circle id="sa" cx="300" cy="290" r="14" fill="#8F8A80"/>
  <g id="fast"><rect x="-170" y="830" width="1060" height="110" rx="14" fill="#FBF9F4" stroke="#8F8A80" stroke-width="3"/><path d="{jet(-150, 900, 1020, 16)}" fill="none" stroke="#C0392B" stroke-width="4"/></g>
  <g id="slow"><rect x="-170" y="830" width="1060" height="110" rx="14" fill="#FBF9F4" stroke="#8F8A80" stroke-width="3"/><path d="{jet(-150, 900, 1020, 8)}" fill="none" stroke="#2F7D5B" stroke-width="4"/></g>
  <g id="th"><rect x="820" y="160" width="44" height="360" rx="22" fill="#FBF9F4" stroke="#8F8A80" stroke-width="4"/><circle cx="842" cy="550" r="40" fill="#2D6CB0"/><rect id="thf" x="830" y="200" width="24" height="330" rx="12" fill="#2D6CB0"/><text class="s" x="842" y="630" text-anchor="middle">cooling</text></g>
  {lab("l-f", -170, 110, ["A focus near the AV", "junction fires faster", "than the sinus node"], (430, 560), "bad", frm=(100, 200))}
  {lab("l-o", -170, 110, ["The output falls;", "fever and catecholamines", "make it worse"], cls="bad")}
  {lab("l-c", -170, 110, ["Cooling slows and", "stops it"], cls="good")}
""")

save(92, "Junctional ectopic tachycardia", "92", [
 Q("The question. An 8-month-old develops junctional ectopic tachycardia after repair of tetralogy of Fallot. What usually terminates it?",
   "**Junctional ectopic tachycardia** after Fallot repair: usually terminated by"),
 A("The correct answer is {reveal}D. {state}Cooling.",
   ["Beta blockers", "Verapamil", "Potassium", "Cooling", "Bretylium"], 3,
   "**Cool** the child."),
 DIV,
 D("A fast focus at the junction",
   "{f}After repair of defects like tetralogy of Fallot, an automatic focus near the atrioventricular junction can fire faster than the sinus node. {o}The cardiac output falls. Fever and catecholamines make it worse. {c}Cooling the child slows the focus, and stops it.",
   svg,
   [pulse("#foc", "f", times=6, scale=1.4, note="JET: an automatic focus at the AV junction, after congenital repair."), show("#fast", at=0.3, dur=0.4), show("#l-f", at=0.3),
    pulse("#foc", "o", times=6, scale=1.4, note="Haemodynamic compromise; fever and inotropes accelerate it."), hide("#l-f", dur=0.2), show("#l-o", at=0.3),
    show("#th", "c", dur=0.6, note="Treatment: cooling (core temperature 34-35 °C); amiodarone."), to("#thf", at=0.5, attr={"y": 400, "height": 130}, dur=2.0), hide("#fast", at=1.6, dur=0.4), show("#slow", at=1.8, dur=0.4), hide("#l-o", dur=0.2), show("#l-c", at=0.3)],
   hidden=["#fast", "#slow", "#th", "#l-f", "#l-o", "#l-c"]),
 WN("Why not the others? {a}Beta blockers, {b}verapamil {c}and potassium do not reliably stop this rhythm. {e}Amiodarone is the drug that is used, together with cooling.",
    [W("a", "A · beta blockers", "do not **reliably** stop it"), W("b", "B · verapamil", "do not **reliably** stop it"), W("c", "C · potassium", "does not stop it"), W("e", "E · bretylium", "**amiodarone** is used instead")]),
 R("Take home. {a}A hot, stimulated junction runs fast; a cool one slows. {answer}Cooling terminates junctional ectopic tachycardia.",
   [("a", "JET: **cool**, reduce catecholamines, amiodarone")],
   "D · **Cooling**"),
])
