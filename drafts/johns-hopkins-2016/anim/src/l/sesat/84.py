from sb import *
from atlas import *
from propk import *
from chestk import *
from aok import on

GOLD = "#E3A92B"; STL = PAL["steel"]
NEWL = "M310 250 C350 214 420 200 452 236 C470 262 466 320 470 380 C474 470 520 560 590 624 C616 646 634 656 652 664"
glow = '<ellipse id="glow" cx="720" cy="254" rx="96" ry="78" fill="#D63C20" opacity="0"/>'
inf = (f'<path id="infline" d="{ICD_LEAD}" fill="none" stroke="#D63C20" stroke-width="18" stroke-linecap="round" stroke-opacity=".45"/><circle id="veg" cx="578" cy="614" r="22" fill="#B5362A" opacity="0"/>'
       f'<path id="f-lead" d="{ICD_LEAD}" fill="none" stroke="none"/>')
new = (f'<g id="newsys" opacity="0"><path d="{NEWL}" fill="none" stroke="{STL[4]}" stroke-width="8" stroke-linecap="round"/><path d="{NEWL}" fill="none" stroke="{STL[1]}" stroke-width="4" stroke-linecap="round"/>'
       f'<path d="M520 560 C546 590 590 630 652 664" fill="none" stroke="{STL[3]}" stroke-width="12" stroke-linecap="round" stroke-dasharray="3 5"/>'
       f'<rect x="228" y="214" width="104" height="80" rx="30" fill="{STL[1]}" stroke="{STL[4]}" stroke-width="4"/><rect x="264" y="206" width="52" height="20" rx="8" fill="{STL[0]}" stroke="{STL[4]}" stroke-width="3"/>'
       f'<path d="M250 262 L310 262" stroke="{STL[3]}" stroke-width="4" stroke-linecap="round"/></g>')
base = chest(veins=False) + glow + icd(True) + inf
d1 = SVG(VB_CH, base)
d2 = SVG(VB_CH, on(base.replace('fill="#D63C20" opacity="0"', 'fill="#D63C20" opacity=".55"'), "veg") + new)

save(84, "An exposed defibrillator generator", "84", [
 Q("The question. A month after a generator change, the pocket of a fifteen-year-old defibrillator turned red. Oral antibiotics failed; now the generator is exposed. The best strategy?",
   "ICD for 15 years. One month after a generator change: redness, drainage; cephalexin failed. Now the **generator is exposed**.", ask="The best strategy?"),
 A("The answer is {reveal}C. {state}Remove generator and lead; later, place a new system on the opposite side.",
   ["Irrigate the pocket with antibiotics and place a new generator", "Reclose the wound and continue long-term antibiotics",
    "Remove the ICD and its lead; later place a new system on the contralateral side", "Remove only the generator and place a new ICD and lead system on the contralateral side"], 2,
   "**Remove generator and lead**; new system later, other side."),
 DIV,
 D("An eroded pocket is an infected system",
   "{e}An exposed generator means an infected pocket, {w}and oral antibiotics have already failed. {l}Bacteria track along the lead, through the veins, {v}into the heart. The whole system is contaminated.",
   d1,
   [beat("#ch-heart", scale=.97, bpm=70),
    to("#glow", "e", opacity=.55, dur=1.0, note="An exposed generator: an infected pocket."),
    pulse("#glow", "w", times=2, note="Oral antibiotics have already failed."),
    drw("#infline", "l", dur=2.6), flow("#f-lead", "l", color=GOLD, r=6, count=4, dur=3.0, note="Bacteria track along the lead"),
    to("#veg", "v", opacity=.9, dur=.8, note="into the heart: the whole system.")]),
 D("All out; back in later, elsewhere",
   "{x}So generator and lead both come out, however old the lead. {t}The infection is treated. {n}Later, a new system goes in on the opposite side, {o}away from the infected pocket.",
   d2,
   [beat("#ch-heart", scale=.97, bpm=70),
    to("#icd, #infline, #veg", "x", opacity=0, y=-40, dur=1.4, note="Generator and lead: all of it out."),
    to("#glow", "t", opacity=0, dur=1.6, note="Then the infection is treated."),
    to("#newsys", "n", opacity=1, dur=1.2, note="Later: a new system, on the other side."),
    pulse("#newsys", "o", times=2, note="Away from the infected pocket.")]),
 WN("{d}Removing only the generator leaves infected leads: relapse and endocarditis follow. {b}Reclosure with long-term antibiotics, {a}or irrigation and a new generator, fails too.",
    [W("d", 3, "Old leads stay infected: **relapse**, endocarditis."), W("b", 1, "Antibiotics **cannot sterilise** hardware."), W("a", 0, "The new generator **is infected** too.")]),
 R("Take home. {a}An eroded device is an infected system. {b}Remove it all; reimplant later. {answer}Complete removal, then a contralateral system.",
   [("a", "Erosion: the **whole system** is infected"), ("b", "Remove **all of it**; reimplant later")],
   "**Complete removal**, then a **contralateral** system"),
])
