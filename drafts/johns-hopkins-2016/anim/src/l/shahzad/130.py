from sb import *
from atlas import *
from parts import brain_small, badge

VEG = "M392 590 C380 568 396 546 414 554 C426 536 452 544 448 564 C466 570 460 596 440 600 C430 616 400 612 392 590 Z"
svg = SVG("-260 -310 1500 1250", f'<g transform="translate(450 -150) scale(1.35) translate(-450 150)"><g transform="translate(-190 -20)">{brain_small(emboli=True)}</g></g>' + root(cx=450, y1=700, top=120) + f"""
  <path id="veg" d="{VEG}" fill="#B9A24A" stroke="#6E5E1E" stroke-width="4"/>
  <path id="up" d="M420 580 C430 440 450 300 450 120 C450 20 446 -60 440 -130" fill="none" stroke="none"/>
  {badge("b-s", 720, 480, "Staph. aureus", "#C0392B")}
  {lab("l-v", 720, 660, ["a vegetation on", "the aortic valve"], (430, 580), "hl", frm=(714, 654))}
  {lab("l-e", 640, 120, ["pieces break off", "and reach the brain:", "stroke is the", "commonest event"], cls="bad")}
  {lab("l-s", 640, 120, ["aggressive, destructive;", "large, friable vegetations:", "more brain complications"], cls="bad")}
""")

save(130, "Endocarditis and the brain", "130", [
 Q("The question. A forty-two year old man with an embolic stroke has aortic valve endocarditis. Which statement about embolism and neurological complications of endocarditis is correct?",
   "Endocarditis: which is correct about **emboli to the brain**?", facts=["42-year-old man", "Embolic stroke", "Aortic valve endocarditis"]),
 A("The correct answer is {reveal}C. {state}Staphylococcus aureus infection increases the risk of neurological complications.",
   ["A mycotic aneurysm contraindicates early surgery", "Brain abscess is the commonest neurological event", "Staph. aureus raises the risk of neurological complications",
    "Neurological events raise overall mortality by 50%", "Vegetation size does not affect embolism"], 2,
   "**Staph. aureus** raises the neurological risk."),
 DIV,
 D("From the valve to the brain",
   "{v}In endocarditis, a vegetation grows on the aortic valve. {e}Pieces of it break off and are carried to the brain. Stroke is by far the commonest neurological event. {s}Staphylococcus aureus is aggressive and destructive. It makes large, friable vegetations, and so it raises the risk to the brain.",
   svg,
   [show("#veg", "v", pop=True, note="Aortic valve vegetation."), show("#l-v", at=0.4),
    flow("#up", "e", until="s", count=3, dur=1.6, color="#6E5E1E", r=9), show("#emb", at=1.4), show("#l-e", at=0.3, note="Stroke: the commonest neurological event."),
    show("#b-s", "s", pop=True, note="S. aureus: large friable vegetations, more neurological complications."), to("#veg", at=0.4, scale=1.6, svgOrigin="420 580", dur=1.2), flow("#up", at=0.8, count=6, dur=1.1, color="#6E5E1E", r=10),
    hide("#l-e", dur=0.2), show("#l-s", at=0.3)],
   hidden=["#emb", "#veg", "#b-s", "#l-v", "#l-e", "#l-s"]),
 WN("{e}Size matters: large or growing vegetations embolise more. {b}Stroke, not brain abscess, is the commonest event. {a}And a mycotic aneurysm may shrink once the heart infection is removed: it does not forbid early surgery.",
    [W("e", "Size does not matter", "**Large or growing** vegetations embolise more."), W("b", "Abscess is commonest", "**Stroke** is far commoner."),
     W("a", "Mycotic aneurysm forbids surgery", "It may **regress** after the infection is removed.")]),
 R("Take home. {a}Large vegetations throw more emboli, and stroke is the usual result. {answer}Staphylococcus aureus raises the risk to the brain.",
   [("a", "Bigger vegetation, more **emboli**; stroke commonest")],
   "C · **Staph. aureus** raises the risk"),
])
