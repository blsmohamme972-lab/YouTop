from sb import *
from atlas import *

UP = "M120 500 L300 500 C380 490 460 380 560 330 C640 300 720 290 800 290 C860 290 900 300 940 306"
LO = "M120 500 L300 500 C380 510 460 620 560 670 C640 700 720 710 800 710 C860 710 900 700 940 694"
TICK = lambda i, x, y: f'<g id="{i}"><circle cx="{x}" cy="{y}" r="20" fill="#2F7D5B"/><path d="M{x - 9} {y} L{x - 2} {y + 8} L{x + 10} {y - 8}" stroke="#FBF9F4" stroke-width="5" fill="none" stroke-linecap="round"/></g>'
svg = SVG("60 160 940 760", DEFS + f"""
  <path id="up" d="{UP}" fill="none" stroke="#25282D" stroke-width="7"/><path id="lo" d="{LO}" fill="none" stroke="#25282D" stroke-width="7"/>
  <g id="r"><path d="M120 560 L300 560 M120 546 L120 574 M300 546 L300 574" stroke="#5B6EBA" stroke-width="5"/><text class="s" x="210" y="604" text-anchor="middle">R 6 min</text><text class="s" x="210" y="636" text-anchor="middle">(5-10)</text></g>
  <g id="al"><path d="M300 500 L540 360" stroke="#C3952E" stroke-width="5" stroke-dasharray="10 8"/><path d="M380 500 A80 80 0 0 0 370 460" fill="none" stroke="#C3952E" stroke-width="5"/><text class="s" x="440" y="262">α 58° (53-72), K 2 min</text></g>
  <g id="ma"><path d="M820 290 L820 710 M806 290 L834 290 M806 710 L834 710" stroke="#8E5C80" stroke-width="5"/><text class="s" x="844" y="490">MA</text><text class="s" x="844" y="522">60 mm</text><text class="s" x="844" y="554">(50-70)</text></g>
  <g id="ly"><text class="s" x="700" y="780">LY30 5% (0-8)</text></g>
  {TICK("t1", 210, 680)}{TICK("t2", 410, 252)}{TICK("t3", 900, 600)}{TICK("t4", 670, 770)}
  {lab("l-n", 80, 860, ["All normal: look for a surgical cause of the bleeding"], cls="good")}
""")

save(36, "Bleeding after surgery", "36", [
 Q("The question. After aortic valve replacement, chest drain losses are high. The thromboelastogram shows: R six minutes, K two minutes, alpha fifty-eight degrees, M A sixty millimetres, L Y thirty five percent. Which is correct?",
   "Bleeding after AVR. TEG: R 6 min, K 2 min, α 58°, MA 60 mm, LY30 5%. Which is correct?", facts=["R 6 min", "K 2 min", "α 58°", "MA 60 mm", "LY30 5%"]),
 A("The correct answer is {reveal}D. {state}This patient has normal coagulation.",
   ["This patient is deficient in clotting factors", "This patient has low levels of fibrinogen", "The bleeding will be best treated by cryoprecipitate",
    "This patient has normal coagulation", "This patient has excessive fibrinolysis"], 3,
   "Every TEG value is **normal**: **normal coagulation**."),
 DIV,
 D("Reading the tracing",
   "{r}R is the time to the first fibrin: six minutes, normal is five to ten. {a}K and the alpha angle show how fast the clot builds: two minutes and fifty-eight degrees, both normal. {m}The maximum amplitude is the clot's strength, from platelets and fibrin: sixty, normal. {l}L Y thirty measures lysis: five percent, normal. {n}So clotting is normal, and continued bleeding points to a surgical source.",
   svg,
   [drw("#up, #lo", at=0.0, dur=2.4, ease="none", note="Thromboelastography: the whole of clotting, from first fibrin to lysis."), show("#r", "r", dur=0.5), show("#t1", at=0.8, pop=True),
    show("#al", "a", dur=0.6, note="K and alpha: speed of clot formation (fibrinogen, platelets)."), show("#t2", at=1.0, pop=True),
    show("#ma", "m", dur=0.6, note="MA: ultimate clot strength (platelets and fibrin)."), show("#t3", at=1.0, pop=True),
    show("#ly", "l", dur=0.5, note="LY30: fibrinolysis."), show("#t4", at=0.8, pop=True),
    show("#l-n", "n", note="Normal coagulation with ongoing losses: a surgical source.")],
   hidden=["#up", "#lo", "#r", "#al", "#ma", "#ly", "#t1", "#t2", "#t3", "#t4", "#l-n"]),
 TB("If it were abnormal", "{a}A long R means factors are missing. {b}A low angle, fibrinogen. {c}A low M A, platelets. {d}A high L Y thirty, fibrinolysis.",
    ["Abnormal", "Means", "Give"],
    [ROW(["Long R", "factor deficiency", "plasma"], "a"), ROW(["Low α, long K", "low fibrinogen", "cryoprecipitate"], "b"), ROW(["Low MA", "platelets", "platelets"], "c"), ROW(["High LY30", "fibrinolysis", "antifibrinolytic"], "d")]),
 R("Take home. {a}A normal tracing in a bleeding patient sends him back to theatre. {answer}This patient has normal coagulation.",
   [("a", "Normal TEG + bleeding: think **surgical**")],
   "D · **Normal coagulation**"),
])
