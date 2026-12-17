from sb import *
from atlas import *
from cabgk import *
from propk import *
from lax import *
from neurok import *

endo = SVG(VB, lax(sysmv="prolapse") + lx_abscess() + lx_veg("pl", .7) + lx_names())
ct = SVG("90 30 820 880", ct_head())

save(75, "Endocarditis, abscess and a small stroke", "75", [
 Q("The question. A woman has staphylococcal mitral endocarditis with a large vegetation, severe regurgitation and an abscess. A small ischaemic stroke follows and resolves completely. The best next step?",
   "Staphylococcus aureus endocarditis: **1.5 cm vegetation**, severe mitral regurgitation, **annular abscess**. Day 2: **ischaemic stroke** on CT, fully resolved in 48 hours.", ask="The best next step?"),
 A("The answer is {reveal}D. {state}Surgery, if the repeat CT shows no cerebral haemorrhage.",
   ["Intravenous antibiotics (IV) for 6 weeks and schedule for surgery", "IV antibiotics for 8 weeks and repeat TTE", "IV antibiotics for 2 weeks and repeat CT", "Surgery if the repeat CT shows no cerebral hemorrhage"], 3,
   "**Surgery now**, if the repeat CT shows no haemorrhage."),
 DIV,
 D("Why surgery cannot wait",
   "{a}An abscess does not heal with antibiotics alone. {v}The large, mobile vegetation has already sent one embolus to the brain, {e}and more will follow.",
   endo,
   [*lax_beat("prolapse", jet="mra"), lx_ride("#lx-veg", "pl", .7, "prolapse"),
    pulse("#lx-abs", "a", times=2, note="An abscess does not heal with antibiotics."),
    pulse("#lx-veg", "v", times=2, note="Large and mobile: it has embolised once."),
    flow("#f-lx-out", "e", color="#8F7E2E", r=7, count=3, dur=1.6, note="More emboli will follow.")]),
 D("Only blood in the brain makes it wait",
   "{h}Bypass needs full heparin. {i}After an ischaemic stroke without bleeding that is safe, and waiting risks new emboli. {b}But blood on the CT would spread under heparin: {w}then surgery waits about four weeks.",
   ct,
   [note("Bypass needs full heparin.", "h"), show("#ct-isc", "i", note="Ischaemic stroke, no blood: operate."),
    show("#ct-bleed", "b", note="Blood on the CT would spread under heparin."), to("#ct-bleed", "b", at=.8, scale=1.3, transformOrigin="50% 50%", dur=1.6),
    note("Haemorrhage: surgery waits about 4 weeks.", "w")]),
 WN("{a}Six weeks of antibiotics leave the abscess and the emboli. {b}So do eight weeks. {c}Two more weeks gain nothing once haemorrhage is excluded.",
    [W("a", 0, "The abscess and the emboli **remain**."), W("b", 1, "The same, for **longer**."), W("c", 2, "Waiting **gains nothing** without haemorrhage.")]),
 R("Take home. {a}Endocarditis with an abscess needs early surgery. {b}A small ischaemic stroke is no reason to wait; a haemorrhage is. {answer}Surgery, if the repeat CT shows no haemorrhage.",
   [("a", "Abscess, big vegetation, emboli: **early surgery**"), ("b", "Ischaemic stroke: **operate**; haemorrhage: wait")],
   "**Surgery if the CT shows no haemorrhage**"),
])
