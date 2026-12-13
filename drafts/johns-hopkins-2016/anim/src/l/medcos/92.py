from sb import *
from atlas import *
from parts import badge

svg = SVG("60 80 1220 860", person(330, 760, "walker", "ven", 420) + f"""
  <g id="gen"><rect x="300" y="430" width="70" height="46" rx="14" fill="#B9BEC6" stroke="#565A61" stroke-width="3"/></g>
  <g id="acc"><rect x="700" y="240" width="300" height="200" rx="26" fill="#B9BEC6" stroke="#565A61" stroke-width="5"/>
   <rect x="780" y="300" width="140" height="80" rx="10" fill="#E3D0B0" stroke="#7A5418" stroke-width="3"/><text class="s" x="850" y="350" text-anchor="middle">crystal</text></g>
  <g id="g1">{gauge("rt", 1080, 240, 80, 420, "#C0392B", "rate", 0.3)}</g>
  {lab("l-m", 700, 560, ["it senses body motion:", "a piezoelectric crystal", "or an accelerometer"], (850, 380), "good")}
""")

save(92, "What drives a rate-responsive pacemaker", "92", [
 Q("The question. Which physiologic parameter do rate-modulated pacemakers use most often?", "**Rate-modulated pacing**: commonest sensor?"),
 A("The answer is {reveal}D. {state}Body motion.", ["QT interval", "Venous blood temperature", "Mixed venous oxygen saturation", "Body motion"], 3, "**Body motion**."),
 DIV,
 D("Move, and the rate rises",
   "{s}When the sinus node cannot speed up, a rate-modulated pacemaker uses a sensor instead. {m}The most common senses body motion, with a piezoelectric crystal or an accelerometer in the generator. {r}As the patient walks, the pacing rate rises.",
   svg,
   [show("#gen", "s", pop=True, note="Generator in the chest."), show("#acc", at=0.4, dur=0.6),
    pulse("#acc", "m", times=3, scale=1.03, note="Activity sensor: crystal or accelerometer."), show("#l-m", at=0.6),
    to("#walker", "r", x=60, dur=0.6, repeat=3, yoyo=True), show("#g1", at=0.2, dur=0.4), to("#rtf", at=0.6, attr=gset(240, 420, 0.85), dur=1.6, note="The pacing rate rises with activity.")],
   hidden=["#gen", "#acc", "#g1", "#l-m"]),
 P("Other sensors",
   "{a}The QT interval, the temperature of venous blood, the mixed venous oxygen saturation and the minute ventilation have all been used, but less often than motion. Some devices combine two sensors, so that the rate follows effort more closely.",
   [I("a", "QT, temperature, SvO2, ventilation", "used less often", "")]),
 R("Take home. {a}Simple, sturdy, and in the generator. {answer}Body motion.",
   [("a", "Rate response: **motion sensor**")],
   "D · **Body motion**"),
])
