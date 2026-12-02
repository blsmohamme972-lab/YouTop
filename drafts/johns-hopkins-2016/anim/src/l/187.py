from sb import *
import random
random.seed(7)

cells = ""
for i in range(12):
    x = 60 + 65 * i
    cid = f' id="e{i}"' if i in (5, 6) else ""
    cells += f'<g{cid} class="cell"><rect class="tissue" x="{x}" y="298" width="62" height="36" rx="9"/><ellipse cx="{x+31}" cy="316" rx="11" ry="6" fill="#B08968"/></g>\n'
plts = "".join(f'<ellipse cx="{x}" cy="{y}" rx="17" ry="9" fill="#F3E9D2" stroke="#BFAE84" stroke-width="2"/>'
               for x, y in [(410, 308), (440, 306), (470, 308), (498, 308), (425, 290), (455, 288), (485, 290), (440, 272), (470, 272), (455, 256)])
bugs = ""
for k in range(22):
    x = random.randint(398, 506); y = random.randint(200, 304)
    if abs(x - 452) < 62 - (304 - y) * 0.28:
        bugs += f'<circle cx="{x}" cy="{y}" r="6.5" fill="#4ADE80"/>'

svg = SVG("0 40 900 650", f"""
  <rect x="60" y="70" width="780" height="262" fill="#3A1015"/>
  <text class="mono" x="84" y="112">BLOOD</text>
  <rect class="muscle" x="60" y="332" width="780" height="228"/>
  <text class="mono" x="450" y="486" text-anchor="middle" style="fill:rgba(255,255,255,.75)">MYOCARDIUM</text>
  <rect id="epi" x="60" y="560" width="780" height="30" fill="#A8894F" stroke="#D9BE84" stroke-width="3"/>
  <rect id="bare" x="388" y="320" width="126" height="14" fill="#E8A33D"/>
  {cells}
  <path id="jet" d="M150 96 C260 126 380 204 448 296" fill="none"/>
  <path id="stream" d="M60 170 C300 140 600 215 840 170" fill="none"/>
  <g id="nbte">{plts}</g>
  <path id="fib" d="M392 318 L470 262 M512 318 L436 262 M402 297 L506 297" fill="none" stroke="#F87171" stroke-width="3" stroke-linecap="round"/>
  <g id="stuck"><circle cx="428" cy="282" r="7" fill="#4ADE80"/><circle cx="463" cy="264" r="7" fill="#4ADE80"/><circle cx="490" cy="300" r="7" fill="#4ADE80"/></g>
  <g id="veg"><path d="M384 320 C356 250 398 190 452 182 C508 176 550 240 520 320 Z" fill="#D9C7A0" stroke="#F3E9D2" stroke-width="3"/>{bugs}</g>
  <g id="l-in"><text class="good" x="84" y="386">Endocardium: the inner lining</text><path class="lead good" d="M120 356 L120 338"/></g>
  <g id="l-out"><text class="bad" x="84" y="640">Epicardium: the outer surface</text><path class="lead bad" d="M120 612 L120 594"/></g>
  <g id="l-dmg"><text class="bad" x="566" y="236">Endothelium</text><text class="bad" x="566" y="272">stripped</text><path class="lead bad" d="M560 262 L512 312"/></g>
  <g id="l-nbte"><text class="hl" x="566" y="236">Sterile thrombus</text><text class="s" x="566" y="270">platelets and fibrin</text><path class="lead hl" d="M560 250 L510 284"/></g>
  <g id="l-bact"><text class="good" x="566" y="130">Bacteraemia</text></g>
  <g id="l-veg"><text class="bad" x="566" y="236">Vegetation</text><path class="lead bad" d="M560 236 L524 250"/></g>
""")

save(187, "Infective endocarditis", "38.2", [
 Q("The question. Which statement about the pathogenesis of endocarditis is incorrect?",
   "Which is **incorrect** regarding the **pathogenesis** of endocarditis?"),
 A("The correct answer is {reveal}A: damage occurs to the epicardial surface. {state}That is wrong. The damage is to the endocardium, the inner surface.",
   ["Damage occurs to the epicardial surface of a cardiac structure", "Thrombus and platelets accumulate on the damaged surface",
    "The patient develops a transient bloodstream infection", "Infectious organisms deposit on the nonbacterial thrombotic focus",
    "Organisms multiply at the infected site"], 0,
   "Endocarditis begins with damage to the **endocardium**, the inner surface, not the epicardium."),
 DIV,
 D("How a vegetation forms",
   "{inn}Endocarditis begins on the endocardium, the inner lining that faces the blood, {out}not on the epicardium, the outer surface. {dmg}A turbulent jet strips the endothelium. {plt}Platelets and fibrin cover the bare spot: a sterile thrombus. {bact}Bacteria pass by in the blood, {stick}stick to it, {grow}and multiply into a vegetation.",
   svg,
   [pulse(".cell", "inn", times=1, scale=1.12, note="The endocardium lines the inside of the heart, facing the blood."), show("#l-in"),
    to("#epi", "out", fill="#F87171", dur=0.4, repeat=1, yoyo=True), show("#l-out"),
    flow("#jet", "dmg", until="plt", count=6, dur=0.9, note="A turbulent jet strips the endothelium."),
    to("#e5, #e6", x=70, y=-70, rotation=50, opacity=0, dur=0.9, at=0.5, transformOrigin="50% 50%"), show("#bare", at=0.6), show("#l-dmg", at=0.6),
    hide("#l-dmg", "plt", dur=0.25),
    show("#nbte ellipse", pop=True, stagger=0.09, dur=0.35, note="Platelets and fibrin cover the bare spot: a sterile thrombus."),
    drw("#fib", dur=0.8, at=0.8), show("#l-nbte", at=0.6),
    flow("#stream", "bact", count=7, dur=2.4, color="#4ADE80", r=7, note="A transient bacteraemia brings organisms past the thrombus."), show("#l-bact"),
    show("#stuck circle", "stick", pop=True, stagger=0.15, note="They stick to it..."),
    hide("#l-nbte", "grow", dur=0.25),
    show("#veg", pop=True, dur=1.1, note="...and multiply, sheltered inside: a vegetation."), hide("#nbte, #fib, #stuck", dur=0.6, at=0.3), show("#l-veg", at=0.7),
    to("#veg", rotation=5, svgOrigin="452 320", dur=0.7, repeat=7, yoyo=True, ease="sine.inOut", at=1.2)],
   hidden=["#bare"]),
 F("Where vegetations sit",
   "The vegetation sits where the jet strikes: {ao}on an aortic cusp, {mi}or on the atrial side of a mitral leaflet.",
   "lib:images/kirklin-5e/fig-14.4.jpg", "Kirklin/Barratt-Boyes Cardiac Surgery, 5th ed., Fig. 14.4",
   [M("ring", "ao", x=0.286, y=0.272, r=0.045, label="Aortic valve vegetation", tone="hl", side="bottom"),
    M("ring", "mi", x=0.31, y=0.895, r=0.05, label="Mitral valve vegetation", tone="hl", side="top")],
   crop={"x": 0, "y": 0, "w": 0.5, "h": 1}),
 R("Take home. {a}Damaged endothelium, sterile thrombus, bacteraemia, vegetation. {answer}It begins on the endocardium, never the epicardium.",
   [("a", "Damaged endothelium, **sterile thrombus**, bacteraemia, vegetation")],
   "A · The damage is **endocardial**, not epicardial"),
])
