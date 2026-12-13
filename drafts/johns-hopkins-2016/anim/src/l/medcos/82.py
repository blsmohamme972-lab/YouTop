from sb import *
from atlas import *
from h4 import h4
from parts import af, ecg

svg = SVG("-200 30 1480 900", h4() + f"""
  <path id="x" d="M478 436 L522 480 M522 436 L478 480" stroke="#C0392B" stroke-width="12" stroke-linecap="round"/>
  <g id="pm"><rect x="-120" y="120" width="150" height="100" rx="30" fill="#B9BEC6" stroke="#565A61" stroke-width="4"/><path d="M30 170 C150 170 260 120 330 200 C380 300 380 520 380 700" fill="none" stroke="#565A61" stroke-width="6"/></g>
  <path id="afr" d="{af(-180, 820, 300, 10)}" fill="none" stroke="#C0392B" stroke-width="4"/>
  <path id="reg" d="{ecg(880, 820, 360, 5)}" fill="none" stroke="#2F7D5B" stroke-width="4"/>
  {lab("l-x", 870, 560, ["the His bundle is", "ablated; a pacemaker", "drives the ventricles"], (500, 458), "good")}
  {lab("l-a", 130, 640, ["the atria still", "fibrillate: no AV", "synchrony, clots"], (330, 360), "bad", anchor="end")}
""")

save(82, "Four operations for atrial fibrillation", "82", [
 Q("The question. Which harms of atrial fibrillation does His bundle ablation, with a pacemaker, correct?", "**His bundle ablation** + pacemaker corrects which harms of AF?"),
 A("The answer is {reveal}A. {state}Only the sensation of an irregular rhythm.",
   ["Sensation of an irregular rhythm", "Loss of AV synchrony", "Thromboembolism"], 0, "Only the **irregular sensation**."),
 DIV,
 D("Regular ventricles, fibrillating atria",
   "{x}His bundle ablation cuts the path from the atria to the ventricles, and a pacemaker drives the ventricles at a regular rate. So the patient no longer feels an irregular heartbeat. {a}But the atria still fibrillate: atrial and ventricular beats are not in step, and clots can still form.",
   svg,
   [show("#x", "x", pop=True, note="His bundle ablation."), show("#pm", at=0.4, dur=0.8), drw("#reg", at=1.0, dur=1.4, note="Paced: a regular ventricular rhythm."), show("#l-x", at=0.8),
    drw("#afr", "a", dur=1.4, note="The atria still fibrillate."), pulse("#ra", at=0.2, times=4, scale=1.02), pulse("#la", at=0.2, times=4, scale=1.02), show("#l-a", at=0.6)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#x", "#pm", "#afr", "#reg", "#l-x", "#l-a"]),
 TB("What each operation fixes",
   "{h}His ablation and the corridor operation fix only the irregular feeling. {l}Left atrial isolation also restores AV synchrony. {m}Only the maze fixes all three, clots included.",
   ["Operation", "Irregular feel · AV synchrony · Clots"],
   [ROW(["His ablation + pacer", "✓ · ✗ · ✗"], "h", hi=True), ROW(["Corridor", "✓ · ✗ · ✗"]), ROW(["Left atrial isolation", "✓ · ✓ · ✗"], "l"), ROW(["Maze", "✓ · ✓ · ✓"], "m")]),
 R("Take home. {a}A regular pulse, but the atria still fibrillate. {answer}Only the irregular sensation.",
   [("a", "His ablation: **regular pulse only**")],
   "A · **Irregular sensation**"),
])
