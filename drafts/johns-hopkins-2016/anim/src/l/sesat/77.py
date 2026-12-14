from sb import *
from atlas import *
from propk import *

GOLD, EDGE, SKIN, SKO = "#E3A92B", "#8A6410", "#F0C9B0", "#B0805E"
def bug(i, x, y):
    return f'<g id="{i}">' + "".join(f'<circle cx="{x + a}" cy="{y + b}" r="8" fill="{GOLD}" stroke="{EDGE}" stroke-width="2.5"/>' for a, b in ((-8, -5), (8, -5), (0, 8), (0, -17))) + '</g>'
TOR = "M300 140 C380 110 620 110 700 140 C760 170 790 260 790 360 L784 760 L216 760 L210 360 C210 260 240 170 300 140 Z"
body = (f'<path d="M452 60 L452 150 L548 150 L548 60 Z" fill="#E9BFA4" stroke="{SKO}" stroke-width="5"/><path d="{TOR}" fill="{SKIN}" stroke="{SKO}" stroke-width="5"/>'
        '<path d="M260 210 C340 236 420 236 480 222 M520 222 C580 236 660 236 740 210" fill="none" stroke="#C99A7C" stroke-width="9" stroke-linecap="round"/>'
        f'<ellipse cx="500" cy="-30" rx="96" ry="116" fill="{SKIN}" stroke="{SKO}" stroke-width="5"/>'
        '<path d="M452 -62 C462 -72 478 -72 488 -62 M512 -62 C522 -72 538 -72 548 -62" fill="none" stroke="#7A5A45" stroke-width="5" stroke-linecap="round"/>'
        f'<path d="M500 -46 C494 -14 476 6 484 18 C492 26 508 26 516 18 C524 6 506 -14 500 -46 Z" fill="#E6B79B" stroke="{SKO}" stroke-width="4"/>'
        '<path d="M474 50 C490 60 510 60 526 50" fill="none" stroke="#A8664E" stroke-width="5" stroke-linecap="round"/>')
INC = '<path id="incis" d="M500 262 L500 600" fill="none" stroke="#9E2F25" stroke-width="7" stroke-linecap="round"/>'
SPOT = ((368, 330), (630, 350), (434, 500), (580, 450))
VBX = "130 -160 760 940"
d1 = SVG(VBX, body + '<ellipse id="glow" cx="500" cy="545" rx="44" ry="80" fill="#D63C20" opacity="0"/>' + INC
         + '<g id="bugs">' + bug("bugA", 488, 6) + bug("bugB", 512, 6) + bug("bugC", 494, 20) + bug("bugD", 508, -8) + '</g>'
         + lab("l-n", 640, -70, ["Staph. aureus", "in the nose"], (526, 6)) + lab("l-w", 624, 650, ["sternal", "wound"], (510, 596)))
d2 = SVG(VBX, body + INC + '<g id="nosebugs">' + bug("nbA", 488, 6) + bug("nbB", 512, 6) + '</g>' + "".join(bug("sk" + c, x, y) for c, (x, y) in zip("ABCD", SPOT))
         + '<rect id="wash" x="232" y="250" width="536" height="80" rx="34" fill="#5563B8" opacity="0"/>'
         + '<g id="swab"><path d="M880 64 L716 22" stroke="#8F8A80" stroke-width="8" stroke-linecap="round"/><circle cx="706" cy="20" r="15" fill="#FBF9F4" stroke="#8F8A80" stroke-width="4"/></g>'
         + txt(724, -84, "mupirocin", anchor="start", ident="t-mu") + txt(392, -84, "antiseptic soap", anchor="end", ident="t-so")
         + '<path id="tick" d="M562 500 L598 544 L670 440" fill="none" stroke="#2E7D66" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>')

save(77, "Clearing the nose before the cut", "77", [
 Q("The question. Two weeks after coronary bypass, the lower end of a woman's sternal incision is red, draining and open. What best prevents this?",
   "2 weeks after CABG: **redness, drainage** and an **open area** at the lower end of the sternal incision.", ask="Best prevented by?"),
 A("The answer is {reveal}D. {state}Mupirocin in the nose, and antimicrobial soap for the skin.",
   ["Adding aminoglycoside to vancomycin for prophylaxis", "Antibiotic prophylaxis with vancomycin in preference to cephalosporin",
    "Continuing intravenous antibiotic prophylaxis while mediastinal tubes are in place", "Intranasal mupirocin and topical skin decontamination with antimicrobial soap"], 3,
   "**Nasal mupirocin** and **antimicrobial soap** for the skin."),
 DIV,
 D("Where the bacteria come from",
   "{n}Up to one in three people carry Staphylococcus aureus in the nose. {s}It spreads over the skin, {w}and at surgery enters the wound. {i}Most sternal infections are the patient's own strain.",
   d1,
   [show("#bugs", "n"), show("#l-n", "n", note="Staph. aureus lives in up to 1 nose in 3."),
    to("#bugA", "s", x=-120, y=324, dur=1.8), to("#bugB", "s", x=118, y=344, dur=1.8, at=.15), to("#bugC", "s", x=-60, y=480, dur=2.0, at=.3),
    to("#bugD", "s", x=72, y=458, dur=2.0, at=.45, note="From the nose it spreads over the skin."),
    drw("#incis", "w", dur=.8), show("#l-w", "w"), to("#bugC", "w", x=6, y=500, dur=1.0, at=.7), to("#bugD", "w", x=-8, y=572, dur=1.0, at=.9, note="At surgery it enters the wound."),
    to("#glow", "i", opacity=.5, dur=1.0, note="Usually the patient's own strain.")]),
 D("Clear them before the cut",
   "{m}Mupirocin ointment in the nose, {b}and a chlorhexidine wash of the skin, clear the bacteria before surgery. {r}The wound starts clean. {t}The intravenous antibiotic stops within forty-eight hours.",
   d2,
   [show("#t-mu", "m"), to("#swab", "m", x=-180, dur=1.0), to("#nosebugs", "m", opacity=0, dur=.5, at=1.1, note="Mupirocin ointment clears the nose."), to("#swab", "m", x=0, dur=.8, at=1.9),
    show("#t-so", "b"), to("#wash", "b", opacity=.3, dur=.3), to("#wash", "b", y=420, dur=2.4, at=.3, ease="none"),
    to("#skA", "b", opacity=0, dur=.3, at=.7), to("#skB", "b", opacity=0, dur=.3, at=.8), to("#skD", "b", opacity=0, dur=.3, at=1.4), to("#skC", "b", opacity=0, dur=.3, at=1.7),
    to("#wash", "b", opacity=0, dur=.4, at=2.8, note="Antiseptic soap clears the skin."),
    drw("#incis", "r", dur=.9), drw("#tick", "r", dur=.5, at=.9, note="The wound starts clean."),
    note("The IV antibiotic stops within 48 hours.", "t")]),
 WN("{c}Antibiotics kept on while the drains are in only breed resistance. {b}Vancomycin instead of a cephalosporin, {a}or an added aminoglycoside, protects no better.",
    [W("c", 2, "Only breeds **resistance**."), W("b", 1, "Protects **no better** for most patients."), W("a", 0, "Adds **nothing** to prevention.")]),
 R("Take home. {a}Sternal infection usually comes from the patient's own staphylococci. {b}Clear them before surgery. {answer}Nasal mupirocin and an antiseptic wash.",
   [("a", "Usually the patient's **own staphylococci**"), ("b", "Clear them **before surgery**: nose and skin")],
   "**Nasal mupirocin** and **antiseptic soap**"),
])
