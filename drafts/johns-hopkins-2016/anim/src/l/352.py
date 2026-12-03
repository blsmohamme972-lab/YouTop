from sb import *
from atlas import *

hs = SVG("-110 30 1110 900", f"""
  {ext("tga")}
  <g id="l-a"><path class="lead" d="M470 300 L110 180"/><circle class="dot" cx="110" cy="180" r="5"/><text class="s" x="-96" y="130">aorta in front,</text><text class="s" x="-96" y="162">from the right ventricle</text></g>
  <g id="l-c"><text class="bad big" x="-96" y="800">Blue on day one</text><text class="s" x="-96" y="840">over 90 percent are</text><text class="s" x="-96" y="872">recognized in 24 hours</text></g>
  <g id="l-q"><text class="big" x="790" y="700">...but quiet</text></g>
""")
def beat(x, y):   # one heart beat on a phonocardiogram: first sound, a silent systole, second sound
    s1 = f"M{x} {y} L{x + 8} {y - 54} L{x + 16} {y + 48} L{x + 24} {y - 36} L{x + 32} {y + 26} L{x + 40} {y}"
    s2 = f"M{x + 190} {y} L{x + 197} {y - 40} L{x + 204} {y + 34} L{x + 211} {y - 20} L{x + 218} {y}"
    return s1 + f" L{x + 190} {y} " + s2[s2.index("L"):] + f" L{x + 330} {y}"
def murmur(x, y, a):   # a systolic murmur between the two sounds, of height a
    pts = []; n = 18
    for i in range(n + 1):
        t = i / n; e = a * (1 - (2 * t - 1) ** 2) ** .5 * (1 if i % 2 else -1)
        pts.append(f"{x + 48 + t * 136:.0f} {y + e:.0f}")
    return "M" + " L".join(pts)
T = 'fill="none" stroke="#25282D" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'
GR = "".join(f'<path d="M{x} {y - 80} L{x} {y + 80}" stroke="rgba(37,40,45,.12)" stroke-width="2"/>' for y in (330, 660) for x in range(60, 1041, 70))
pc = SVG("-60 130 1180 760", f"""
  {GR}<path d="M40 330 L1060 330 M40 660 L1060 660" stroke="rgba(37,40,45,.18)" stroke-width="2"/>
  <text class="mono" x="40" y="220">INTACT SEPTUM</text><text class="mono" x="40" y="550">WITH A SEPTAL DEFECT OR OUTFLOW OBSTRUCTION</text>
  <path id="t1" {T} d="{beat(40, 330)} {beat(370, 330)[1:].replace(' ', ' ', 1)} {beat(700, 330)[1:]}"/>
  <path id="t2" {T} d="{beat(40, 660)} {beat(370, 660)[1:]} {beat(700, 660)[1:]}"/>
  <g id="mm" fill="none" stroke="#E8472A" stroke-width="4" stroke-linejoin="round"><path id="m1" d="{murmur(40, 660, 14)}"/><path id="m2" d="{murmur(370, 660, 14)}"/><path id="m3" d="{murmur(700, 660, 14)}"/></g>
  <g id="s12"><text class="s" x="60" y="430" text-anchor="middle">S1</text><text class="s" x="244" y="430" text-anchor="middle">S2</text></g>
  <g id="l-n"><text class="good big" x="1060" y="230" text-anchor="end">Often no murmur</text></g>
  <g id="l-m"><text class="bad big" x="1060" y="790" text-anchor="end">Systolic murmur</text><text class="s" x="1060" y="830" text-anchor="end">and it may grow louder with time</text></g>
""".replace("  M", " L"))

save(352, "Transposition of the great arteries", "74.3", [
 Q("The question. Which is not correct regarding the clinical presentation of transposition of the great arteries?",
   "Which is **not correct** regarding the **clinical presentation of TGA**?"),
 A("The incorrect statement is {reveal}D. {state}Systolic murmurs are not present in ninety percent of infants; with an intact septum there is often no murmur at all.",
   ["D-TGA is the most common cause of cyanosis in infants", "Cyanosis is virtually universal with patients with D-TGA/IVS", "Cyanosis is recognized in over 90 percent of neonates within the first 24 h",
    "Systolic cardiac murmurs are present in 90 percent of infants", "Murmurs may increase over time"], 3,
   "With an intact septum there is often **no murmur**."),
 DIV,
 D("Blue, but quiet",
   "{a}The aorta rises in front, from the right ventricle, and carries blue blood to the body. {c}So cyanosis is the rule: more than ninety percent of these newborns are recognized within the first day. {q}Yet nothing in this heart is narrow, and nothing leaks.",
   hs,
   [show("#l-a", "a", note="The aorta arises from the right ventricle: deoxygenated blood to the body."), pulse("#ao2", at=0.3),
    show("#l-c", "c", note="Cyanosis is nearly universal; over 90 percent are recognized within 24 hours."),
    show("#l-q", "q", note="With an intact septum there is no turbulent flow.")],
   hidden=["#l-a", "#l-c", "#l-q"]),
 D("What the stethoscope hears",
   "{n}With an intact septum, the two heart sounds are followed by silence: often no murmur at all. {m}A murmur belongs to a septal defect, or to outflow obstruction. {g}And as the lung resistance falls, it may grow louder over the first weeks.",
   pc,
   [drw("#t1", "n", dur=2.2, note="Intact septum: first and second heart sounds, often no murmur."), show("#s12", at=0.6), show("#l-n", at=1.6),
    drw("#t2", "m", dur=1.6, note="A systolic murmur points to a VSD or left ventricular outflow obstruction."), show("#mm", at=1.0), show("#l-m", at=1.2),
    to("#m1", "g", attr={"d": murmur(40, 660, 22)}, dur=0.8, note="The murmur may increase as pulmonary vascular resistance falls."), to("#m2", at=0.5, attr={"d": murmur(370, 660, 36)}, dur=0.8), to("#m3", at=1.0, attr={"d": murmur(700, 660, 52)}, dur=0.8)],
   hidden=["#t1", "#t2", "#mm", "#s12", "#l-n", "#l-m"]),
 R("Take home. {a}Transposition is the commonest cyanotic lesion of the newborn, and nearly every baby is blue. {answer}But a systolic murmur is often absent.",
   [("a", "Commonest cyanotic lesion **in the newborn**")],
   "D · **Murmur in 90 percent: false**"),
])
