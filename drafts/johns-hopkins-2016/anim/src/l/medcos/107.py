from sb import *
from atlas import *

COIL = lambda i, x, y, c: f'<g id="{i}">' + "".join(f'<ellipse cx="{x}" cy="{y + k * 16}" rx="110" ry="22" fill="none" stroke="{c}" stroke-width="7"/>' for k in range(4)) + '</g>'
svg = SVG("60 80 1220 860", f"""
  <rect x="80" y="420" width="1140" height="70" fill="#F0C9B0" stroke="#B0805E" stroke-width="4"/><text class="s" x="1200" y="465" text-anchor="end">intact skin</text>
  {COIL("out", 500, 300, "#C3952E")}{COIL("inn", 500, 560, "#C3952E")}
  <g id="fld">{"".join(f'<path d="M{500 + dx} 360 C{500 + dx * 1.6} 430 {500 + dx * 1.6} 480 {500 + dx} 550" fill="none" stroke="#2D6CB0" stroke-width="4" stroke-dasharray="10 8"/>' for dx in (-90, -40, 40, 90))}</g>
  <path id="w1" d="M390 300 L200 300 L200 200" fill="none" stroke="#25282D" stroke-width="5"/><text class="s" x="200" y="180" text-anchor="middle">battery outside</text>
  <path id="w2" d="M610 600 L800 600 L800 720" fill="none" stroke="#25282D" stroke-width="5"/><rect id="pumpi" x="740" y="720" width="120" height="100" rx="20" fill="#B9BEC6" stroke="#565A61" stroke-width="4"/>
  <path id="cur" d="M610 600 L800 600 L800 720" fill="none" stroke="none"/>
  {lab("l-o", 760, 230, ["an outside coil makes a", "changing magnetic field"], (610, 300), "")}
  {lab("l-i", 900, 640, ["it induces a current in", "the implanted coil:", "no wire through the skin"], (610, 580), "good")}
""")

save(107, "Power through the skin", "107", [
 Q("The question. How is electrical energy sent across the body wall to an implanted artificial heart?", "Powering an implanted heart **without wires** uses?"),
 A("The answer is {reveal}B. {state}Inductive coupling.", ["Infrared sensor", "Inductive coupling", "Thermionic coupling", "HPLC", "Infrared spectroscopy"], 1, "**Inductive coupling**."),
 DIV,
 D("Two coils",
   "{s}A wire through the skin is a constant path for infection. {o}So an external coil, driven by a battery, makes a changing magnetic field. {i}It induces a current in a coil implanted under the skin, which powers the pump. That is inductive coupling.",
   svg,
   [show("#w1", "s", dur=0.3), show("#out", "o", dur=0.5), show("#l-o", at=0.4), drw("#fld path", at=0.6, dur=1.0), show("#fld", at=0.6, dur=0.2), to("#fld", at=1.6, attr={"opacity": 0.4}, dur=0.5, repeat=3, yoyo=True),
    show("#inn", "i", dur=0.5), show("#w2", at=0.3), show("#pumpi", at=0.4), flow("#cur", at=0.6, count=4, dur=1.2, color="#E3A33B", r=9, note="Inductive coupling across intact skin."), show("#l-i", at=0.6)],
   hidden=["#out", "#inn", "#fld", "#w1", "#w2", "#pumpi", "#l-o", "#l-i"]),
 P("Why it matters",
   "{i}A driveline through the skin is the main source of infection in implanted pumps. {t}Sending power by induction, across intact skin, removes that path.",
   [I("i", "Drivelines get infected", "", "bad"), I("t", "Transcutaneous energy transfer", "skin stays closed", "good")]),
 WN("{a}Infrared, thermionic and chromatographic methods play no part in sending power.",
    [W("a", "Infrared, thermionic, HPLC", "Not **power transmission**.")]),
 R("Take home. {a}A field across the skin, not a wire. {answer}Inductive coupling.",
   [("a", "**Induction**: no driveline")],
   "B · **Inductive coupling**"),
])
