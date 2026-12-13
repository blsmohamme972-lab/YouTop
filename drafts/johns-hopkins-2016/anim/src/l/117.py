from sb import *
from atlas import *

TUB = "M290 130 L290 450 A210 210 0 0 0 710 450 L710 130"
S = 'fill="none" stroke-linecap="butt"'
svg = SVG("0 60 1000 860", f"""
  {DEFS}{tube(TUB, 118, "steel", "house")}
  <path id="wear" d="M290 450 A210 210 0 0 0 710 450" {S} stroke="#E8472A" stroke-width="84" opacity=".5"/>
  {tube(TUB, 56, "neu", "tubing")}<path d="{TUB}" {S} stroke="#D9584A" stroke-width="34"/>
  <g id="rot"><path d="M330 450 L670 450" stroke="#767D86" stroke-width="30" stroke-linecap="round"/><path d="M330 446 L670 446" stroke="#CBD0D5" stroke-width="12" stroke-linecap="round"/>
    <circle cx="330" cy="450" r="40" fill="#CBD0D5" stroke="#4E545B" stroke-width="5"/><circle cx="670" cy="450" r="40" fill="#CBD0D5" stroke="#4E545B" stroke-width="5"/>
    <circle cx="330" cy="450" r="12" fill="#4E545B"/><circle cx="670" cy="450" r="12" fill="#4E545B"/><circle cx="500" cy="450" r="30" fill="#A2A9B1" stroke="#4E545B" stroke-width="5"/></g>
  <path id="fp" d="{TUB}" fill="none" stroke="none"/><path id="fm" d="M648 598 A210 210 0 0 0 710 450 L710 130" fill="none" stroke="none"/>
  <text class="mono" x="290" y="108" text-anchor="middle">IN</text><text class="mono" x="710" y="108" text-anchor="middle">OUT</text>
  {lab("l-a", 60, 800, ["cheap · low priming volume · can be pulsatile", "flow holds against a rising afterload"], cls="good")}
  {lab("l-m", 60, 800, ["squeezed tubing sheds microparticles:", "a drawback, not an advantage"], cls="bad")}
""")

save(117, "Bypass pumps", "24.2", [
 Q("The question. Which of the following is not an advantage of a roller pump over a centrifugal pump?",
   "Which is **not** an advantage of a **roller pump** over a centrifugal pump?"),
 A("The correct answer is {reveal}D. {state}Generation of microparticles is a disadvantage of the roller pump, not an advantage.",
   ["Reduced cost", "Minimal effects by afterload changes", "Low priming volume", "Generation of microparticles", "Ability to generate pulsatile flow"], 3,
   "**Microparticles** from the tubing are a **drawback**."),
 DIV,
 D("Rollers on a tube",
   "{r}A roller pump is simple. Two rollers turn against a length of tubing, and push the blood ahead of them. {a}That makes it cheap, with a low priming volume. Its flow holds steady when the afterload rises, and it can be made pulsatile. {m}But every pass squeezes the tubing wall, and the wall sheds microparticles into the blood: spallation.",
   svg,
   [to("#rot", "r", rotation=-1800, svgOrigin="500 450", dur=24, ease="none", note="Two rollers compress the tubing and drive the blood forward."), flow("#fp", until="m", count=8, dur=3.6, color="#FBD9D0", r=9),
    show("#l-a", "a", note="Advantages: low cost, low priming volume, flow independent of afterload, pulsatile flow possible."),
    hide("#l-a", "m", dur=0.2), show("#wear", dur=0.8, note="Spallation: the compressed tubing sheds microparticles into the blood."), show("#l-m", at=0.3), flow("#fm", count=10, dur=2.2, color="#3A3F46", r=5), flow("#fp", count=5, dur=3.6, color="#FBD9D0", r=9)],
   hidden=["#wear", "#l-a", "#l-m"]),
 F("Two ways to push blood",
   "{a}Here is the roller pump again: occlusive, so it can also pump air, or burst a blocked line. {b}The centrifugal pump spins a cone instead. It is not occlusive: it causes less blood trauma and cannot pump large volumes of air, but its flow falls when the afterload rises.",
   "lib:images/sabiston-chest/fig-65.9.jpg", "Sabiston & Spencer Surgery of the Chest, Fig. 65.9",
   [M("pointer", "a", x=0.42, y=0.17, label="Roller pump: occlusive"), M("pointer", "b", x=0.5, y=0.72, label="Centrifugal: afterload sensitive", side="top")]),
 R("Take home. {a}The roller pump is cheap, low in prime, steady against afterload and can be pulsatile. {answer}Generating microparticles is not an advantage.",
   [("a", "Roller: cheap, low prime, steady, pulsatile")],
   "D · **Generation of microparticles**"),
])
