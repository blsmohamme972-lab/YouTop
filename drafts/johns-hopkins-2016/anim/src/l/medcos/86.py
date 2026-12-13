from sb import *
from atlas import *

TORSO = "M300 140 C380 110 620 110 700 140 C760 170 790 260 790 360 L780 860 L220 860 L210 360 C210 260 240 170 300 140 Z"
svg = SVG("60 80 1220 860", f"""
  <path d="{TORSO}" fill="#F0C9B0" stroke="#B0805E" stroke-width="5"/>
  <path d="M440 300 C470 420 530 420 560 300" fill="none" stroke="#D9A98C" stroke-width="5"/>
  <g id="pads"><rect x="360" y="330" width="120" height="150" rx="22" fill="#E9E4DA" stroke="#565A61" stroke-width="5"/><rect x="560" y="430" width="120" height="150" rx="22" fill="#E9E4DA" stroke="#565A61" stroke-width="5"/></g>
  <path id="cur" d="M420 410 C460 470 540 480 620 500" fill="none" stroke="none"/>
  <g id="burn"><ellipse cx="420" cy="405" rx="72" ry="88" fill="none" stroke="#C0392B" stroke-width="6" stroke-dasharray="10 8"/></g>
  <g id="mus"><path d="M260 300 L330 330 M250 380 L320 400 M760 380 L700 410" stroke="#C3952E" stroke-width="7" stroke-linecap="round"/></g>
  {lab("l-b", 840, 180, ["skin burns under", "the pads"], (480, 380), "bad")}
  {lab("l-m", 840, 380, ["painful twitching of", "the chest muscles"], (760, 380), "bad")}
  {lab("l-f", 840, 580, ["it may fail to", "capture the heart"], (620, 500), "bad")}
  {lab("l-n", 840, 760, ["it does not cause", "ventricular fibrillation"], cls="good")}
""")

save(86, "Pacing through the skin", "86", [
 Q("The question. Disadvantages of temporary pacing through chest skin electrodes include all of these except which?", "**Transcutaneous pacing**: which is **not** a drawback?"),
 A("The answer is {reveal}C. {state}Ventricular fibrillation.", ["Skin burns", "Painful muscle contractions", "Ventricular fibrillation", "Inability to pace"], 2, "**Ventricular fibrillation**."),
 DIV,
 D("Current through the chest",
   "{p}Transcutaneous pacing sends current between two large pads on the chest. It is a quick emergency bridge. {b}But it can burn the skin, {m}make the chest muscles twitch painfully, {f}and sometimes fail to capture the heart. {n}It does not cause ventricular fibrillation.",
   svg,
   [show("#pads", "p", dur=0.6), flow("#cur", at=0.4, count=6, dur=1.4, color="#E3A33B", r=9, note="Current between anterior chest pads."),
    show("#burn", "b", dur=0.5, note="Skin burns."), show("#l-b", at=0.3),
    show("#mus", "m", dur=0.3), pulse("#mus", at=0.3, times=4, scale=1.06, note="Painful muscle contractions."), show("#l-m", at=0.3),
    show("#l-f", "f", at=0.2, note="Failure to capture."), show("#l-n", "n", at=0.2, note="Not a cause of VF.")],
   hidden=["#pads", "#burn", "#mus", "#l-b", "#l-m", "#l-f", "#l-n"]),
 P("A bridge, not a destination",
   "{t}Skin pacing is used in an emergency, when the heart is too slow and there is no time for a wire. It holds the rhythm only until a transvenous or a permanent pacemaker can be placed.",
   [I("t", "Bridge to transvenous or permanent pacing", "", "good")]),
 R("Take home. {a}Burns, pain, failed capture, but no fibrillation. {answer}Ventricular fibrillation is not a drawback.",
   [("a", "Skin pacing does **not** cause VF")],
   "C · **Ventricular fibrillation**"),
])
