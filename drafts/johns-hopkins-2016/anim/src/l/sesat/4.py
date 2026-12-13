from sb import *
from atlas import *
from parts import lv_long, lv_morph, LVN

LVT = dict(LVN); LVT.update(wall="M250 300 C250 560 350 780 450 824 C580 790 780 540 650 300 Z", cav="M300 300 C300 520 380 720 450 762 C550 730 720 500 600 300 Z",
           post="M600 300 L520 372", cp="M520 372 L596 628", pp=(60, 30))
svg = SVG("100 40 1240 880", DEFS + lv_long(LVN) + f"""
  <path id="ring" d="M296 300 L604 300" stroke="#8F8A80" stroke-width="16" stroke-linecap="round"/>
  <path id="jet" d="M488 360 C478 290 470 220 462 150" fill="none" stroke="#7F92D6" stroke-width="18" stroke-linecap="round" opacity=".8"/>
  {lab("l-d", 860, 520, ["basal inferior wall", "bulges out (dyskinesis)"], (700, 520), "bad")}
  {lab("l-t", 860, 700, ["the papillary muscle pulls", "the posterior leaflet down"], (600, 650), "bad")}
  {lab("l-r", 860, 260, ["a ring shrinks the annulus,", "but the pull remains"], (604, 300), "")}
""")

save(4, "A leaflet held down", "4", [
 Q("The question. In severe ischaemic mitral regurgitation, what is the strongest echo predictor that the leak will return after ring annuloplasty?", "Ischaemic MR: predictor of **recurrence** after a ring?"),
 A("The answer is {reveal}C. {state}Dyskinesis of the basal inferior wall.", ["Annulus diameter", "Anterolateral dyskinesis", "Basal inferior dyskinesis", "Effective regurgitant orifice area"], 2, "**C**."),
 DIV,
 D("The wall pulls the valve",
   "{n}Normally the two mitral leaflets meet. {d}After an inferior infarction, the basal inferior wall bulges outwards in systole. {t}It drags the posteromedial papillary muscle with it, and the papillary muscle tethers the posterior leaflet, so the leaflets no longer meet. {r}A ring makes the annulus smaller, but it cannot undo this pull from below, so the leak returns.",
   svg,
   [pulse("#ant", "n", times=1, scale=1.02),
    *lv_morph(to, LVT, 1.8, cue="d", note="Basal inferior dyskinesis."), show("#l-d", "d", at=1.0),
    pulse("#pp", "t", times=2, scale=1.08, note="The posterior leaflet is tethered."), show("#l-t", at=0.4), show("#jet", at=0.8, dur=0.6),
    show("#ring", "r", dur=0.6, note="A ring cannot undo the pull."), show("#l-r", at=0.4), pulse("#jet", at=1.0, times=2, scale=1.05)],
   hidden=["#ring", "#jet", "#l-d", "#l-t", "#l-r"]),
 P("Repair or replace",
   "{c}Ischaemic regurgitation is Carpentier type three b: restricted leaflet motion in systole. {s}With marked tethering and basal inferior dyskinesis, chordal-sparing replacement is favoured over repair.",
   [I("c", "Carpentier IIIb", "restricted in systole", "neutral"), I("s", "Marked tethering", "chordal-sparing replacement", "good")]),
 WN("{a}Annular diameter {e}and the regurgitant orifice area predict recurrence less well. {b}And the anterolateral wall does not pull on the posterior leaflet.",
    [W("a", "Annulus diameter", "A **weaker** predictor."), W("e", "Orifice area", "A **weaker** predictor."), W("b", "Anterolateral wall", "Does **not** tether the posterior leaflet.")]),
 R("Take home. {a}The basal inferior wall pulls, and a ring cannot stop it. {answer}C.",
   [("a", "**Basal inferior** dyskinesis: ring fails")],
   "C"),
])
