from sb import *
from atlas import *
from parts import sarcomere

GY, GH = 560, 270
dial = ('<path d="M560 780 A140 140 0 0 1 840 780" fill="none" stroke="#8F8A80" stroke-width="10" stroke-linecap="round"/>'
        + "".join(f'<path d="M{700 - 140 * __import__("math").cos(a * 3.1416 / 180):.0f} {780 - 140 * __import__("math").sin(a * 3.1416 / 180):.0f} L{700 - 122 * __import__("math").cos(a * 3.1416 / 180):.0f} {780 - 122 * __import__("math").sin(a * 3.1416 / 180):.0f}" stroke="#8F8A80" stroke-width="5"/>' for a in range(0, 181, 30))
        + '<path id="mark" d="M648 637 L660 670" stroke="#E8472A" stroke-width="10" stroke-linecap="round"/>'
        + '<g id="needle"><path d="M700 780 L590 780" stroke="#25282D" stroke-width="9" stroke-linecap="round"/></g><circle cx="700" cy="780" r="15" fill="#25282D"/>'
        + '<text class="s" x="700" y="836" text-anchor="middle">speed of contraction</text>')
svg = SVG("0 60 1000 860", f"""
  {DEFS}{sarcomere(500, 320, 300)}
  {gauge("gf", 150, GY, 100, GH, "#C97868", "force", 0.08)}
  {dial}
  {lab("l-b", 60, 120, "One sarcomere, one twitch")}
  {lab("l-l", 60, 120, "Longer resting length, or a sudden stretch: more force", cls="hl")}
  {lab("l-r", 60, 120, "Rapid repeated contraction: more force", cls="hl")}
  {lab("l-s", 852, 650, ["same", "speed"], (664, 650), "bad", frm=(846, 640))}
""")
IN, OUT = 62, -56
tw = lambda cue=None, base=0, f=0.5, note=None, at=None: [
    to("#scl", cue, x=IN, dur=0.45, ease="power1.in", **({"note": note} if note else {}), **({"at": at} if at else {})), to("#scr", x=-IN, dur=0.45, ease="power1.in"),
    to("#gff", attr=gset(GY, GH, f), dur=0.45), to("#needle", rotation=70, svgOrigin="700 780", dur=0.45),
    to("#scl", at=0.9, x=base, dur=0.5), to("#scr", x=-base, dur=0.5), to("#needle", rotation=0, svgOrigin="700 780", dur=0.5)]

save(113, "Myocardial mechanics", "23.3", [
 Q("The question. Which of the following influences the speed of myocardial contraction?",
   "Which of the following influences the **speed** of myocardial contraction?"),
 A("The correct answer is {reveal}E. {state}None of the above: resting length, sudden stretch and rapid repeated contraction do not change the speed of contraction.",
   ["Resting length of the myocyte", "Sudden stretch of the myocyte", "Rapid repeated contraction of the myocyte", "All of the above", "None of the above"], 4,
   "**None** of these changes the **speed** of contraction."),
 DIV,
 D("Force changes, speed does not",
   "{b}Watch one sarcomere contract. The bar shows its force, the dial its speed. {l}Now start from a longer resting length, or stretch it suddenly. The force rises: that is the Frank-Starling mechanism. The dial reads the same. {r}Stimulate it rapidly, again and again. The force climbs once more, the staircase effect. {s}And the speed, by the book, is still unchanged.",
   svg,
   tw("b", 0, 0.45, "A twitch: the thin filaments slide in, and the sarcomere shortens.") + [show("#l-b")] +
   [hide("#l-b", "l", dur=0.2), show("#l-l"), to("#scl", x=OUT, dur=0.7, note="A longer resting length or a sudden stretch raises the force: Frank-Starling."), to("#scr", x=-OUT, dur=0.7)] + tw(None, OUT, 0.8, at=1.2) +
   [hide("#l-l", "r", dur=0.2), show("#l-r")] + tw(None, OUT, 0.85, "Rapid repeated contraction raises the force again: the staircase effect.") + tw(None, OUT, 0.95, at=1.5) +
   [show("#l-s", "s", note="The speed of contraction is not changed by any of the three."), pulse("#mark", times=3, scale=1.5)],
   hidden=["#l-b", "#l-l", "#l-r", "#l-s"]),
 P("What sets the speed",
   "{a}Resting length and stretch change how much force the cell makes, so the stroke volume rises. {b}A faster rate adds force as well. {c}But the speed is treated as a property of the muscle itself, set by its contractile proteins.",
   [I("a", "Length and stretch: **more force**", "Frank-Starling"), I("b", "Rapid rate: **more force**", "the staircase effect"), I("c", "Speed: a property of the **contractile proteins**", icon="check")]),
 R("Take home. {a}Length, stretch and rate change the force of contraction, not its speed. {answer}None of the above.",
   [("a", "Length, stretch, rate: **force**, not speed")],
   "E · **None of the above**"),
])
