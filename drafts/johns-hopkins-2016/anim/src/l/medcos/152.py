from sb import *
from atlas import *
from parts import ecg, vt

def spikes(x0, y, n, gap=30):
    return "".join(f'<path d="M{x0 + k * gap} {y - 70} L{x0 + k * gap} {y + 10}" stroke="#2D6CB0" stroke-width="5"/>' for k in range(n))
svg = SVG("60 140 1400 640", f"""
  <g id="s1">{spikes(120, 330, 6)}<text class="s" x="120" y="230">programmed stimulation</text></g>
  <path id="r1" d="{vt(300, 330, 180, 3)}" fill="none" stroke="#C0392B" stroke-width="5"/>
  <path id="n1" d="{ecg(480, 330, 400, 3)}" fill="none" stroke="#2F7D5B" stroke-width="4"/>
  <g id="s2">{spikes(120, 620, 6)}</g>
  <path id="r2" d="{vt(300, 620, 640, 11)}" fill="none" stroke="#C0392B" stroke-width="5"/>
  {lab("l-1", 960, 320, ["fewer than five beats:", "non-inducible"], cls="good")}
  {lab("l-2", 980, 610, ["the patient's own VT:", "inducible, the goal"], cls="bad")}
""")

save(152, "Starting the tachycardia on purpose", "152", [
 Q("The question. A seventy-two-year-old with episodes of ventricular tachycardia is to have an electrophysiological study. Which statements are true?", "**EP study** for VT: which are true?"),
 A("The answers are {reveal}A and B. {state}The goal is to induce the tachycardia, sustained or not; and fewer than five repetitive beats counts as non-inducible.",
   ["Goal: sustained or non-sustained VT", "Under 5 repetitive beats: non-inducible", "Induced re-entry may be normal", "Micro-reentry typical after MI", "Macro-reentry typical of ischaemia"], [0, 1], "**A** and **B**."),
 DIV,
 D("Provoke it, then watch",
   "{s}A catheter in the right ventricle delivers a train of timed stimuli, and then one or more early extra beats. {o}If the heart answers with only a few repetitive beats, fewer than five, and returns to sinus rhythm, the patient is called non-inducible. {i}The goal of the study is to bring out the patient's own tachycardia, sustained or non-sustained, so that it can be studied and treated.",
   svg,
   [show("#s1", "s", dur=0.6, note="A train of stimuli."),
    drw("#r1", "o", dur=0.8), drw("#n1", at=0.8, dur=1.2, note="Fewer than five: non-inducible."), show("#l-1", at=1.2),
    show("#s2", "i", dur=0.5), drw("#r2", at=0.5, dur=2.0, note="The tachycardia induced."), show("#l-2", at=1.4)],
   hidden=["#s1", "#r1", "#n1", "#s2", "#r2", "#l-1", "#l-2"]),
 WN("{c}A re-entrant tachycardia induced from the ventricle is generally pathological, not normal. {d}And the book does not call tachycardia after infarction micro-reentry, {e}nor ischaemic tachycardia macro-reentry.",
    [W("c", "Induced re-entry may be normal", "It is **pathological**."), W("d", "Micro-reentry after MI", "**Not** as the book has it."), W("e", "Macro-reentry in ischaemia", "**Not** as the book has it.")]),
 R("Take home. {a}Induce it to treat it; under five beats is non-inducible. {answer}A and B.",
   [("a", "EP study: **induce** VT; <5 beats = non-inducible")],
   "A, B"),
])
