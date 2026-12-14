from sb import *
from atlas import *
from propk import *

G, B, AM = "#2E7D66", "#D63C20", "#A9690A"; CX = (540, 810); RY = (250, 400, 550)
tick = lambda i, x, y: f'<path id="{i}" d="M{x - 28} {y} L{x - 8} {y + 22} L{x + 30} {y - 26}" fill="none" stroke="{G}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>'
cross = lambda i, x, y: f'<path id="{i}" d="M{x - 23} {y - 23} L{x + 23} {y + 23} M{x + 23} {y - 23} L{x - 23} {y + 23}" fill="none" stroke="{B}" stroke-width="13" stroke-linecap="round"/>'
rows = (("staphylococci,", "sensitive"), ("staphylococci,", "resistant (MRSA)"), ("Gram-negative", "bacteria"))
tab = '<rect id="hl" x="30" y="330" width="940" height="140" rx="14" fill="#F2D97E" opacity="0"/>' + "".join(f'<g id="r{j}">' + txt(40, y - 8, a, anchor="start") + txt(40, y + 34, b, anchor="start") + '</g>' for j, ((a, b), y) in enumerate(zip(rows, RY)))
tab += "".join(f'<path d="M40 {y} L960 {y}" stroke="#D8D2C4" stroke-width="3"/>' for y in (175, 325, 475, 625)) + txt(CX[0], 130, "cefazolin", cls="big") + txt(CX[1], 130, "vancomycin", cls="big")
tab += tick("c00", CX[0], RY[0] + 6) + cross("c10", CX[0], RY[1] + 6) + tick("c20", CX[0], RY[2] + 6)
tab += txt(CX[1], RY[0] + 18, "weaker", ident="c01", style=f"fill:{AM}") + tick("c11", CX[1], RY[1] + 6) + cross("c21", CX[1], RY[2] + 6)
d1 = SVG("0 0 1000 700", tab)
TX, TW = 130, 740
d2 = SVG("0 0 1000 760", txt(500, 110, "cefazolin + vancomycin", cls="big", ident="t-b") + txt(500, 180, "sensitive, resistant, Gram-negative: covered", ident="t-cov")
         + timeline("tl", TX, 340, TW, [(0, "2 hours before", ""), (.5, "1 hour", ""), (1, "incision", "")])
         + span("sv", TX, TX + .5 * TW, 490, col="sky", text="vancomycin: slow infusion") + span("sc", TX + .56 * TW, TX + .94 * TW, 630, col="good", text="cefazolin"))

save(74, "Prophylaxis after a long hospital stay", "74", [
 Q("The question. An obese diabetic woman, transferred after a long stay in another hospital, needs bypass and mitral replacement. Her best antibiotic prophylaxis?",
   "Obese, diabetic, transferred after a **prolonged stay at another hospital**; for CABG and mitral valve replacement.", ask="Her optimal pre-operative antibiotic regimen?"),
 A("The answer is {reveal}B. {state}A first-generation cephalosporin plus a glycopeptide: cefazolin and vancomycin.",
   ["First-generation cephalosporin", "First-generation cephalosporin and a glycopeptide", "Glycopeptide", "Glycopeptide and aminoglycoside"], 1,
   "**Cefazolin plus vancomycin**."),
 DIV,
 D("What each drug misses",
   "{m}After a long hospital stay, her skin may carry resistant staphylococci, {c}which cefazolin does not kill. {v}Vancomycin does, but it is weaker against sensitive strains and misses Gram-negatives.",
   d1,
   [to("#hl", "m", opacity=.55, dur=.7, note="A long stay: resistant staphylococci."), to("#hl", "v", opacity=0, dur=.8, at=3.4),
    show("#c00", "c"), show("#c20", "c", at=.3), show("#c10", "c", at=.6), pulse("#c10", "c", times=2, at=1.0, note="Cefazolin misses the resistant ones."),
    show("#c11", "v"), show("#c01", "v", at=1.2), show("#c21", "v", at=2.4, note="Vancomycin: weaker, and no Gram-negatives.")]),
 D("Both, and on time",
   "{b}Together, they cover all three. {t}Cefazolin goes in within an hour of the incision; vancomycin runs in slowly, so it is started earlier.",
   d2,
   [show("#t-b", "b"), show("#t-cov", "b", at=.5, note="Together: all three are covered."),
    to("#tl-m", "t", x=TW, dur=6.0, ease="none"), show("#sv-x", "t", at=2.6), drw("#sv", "t", dur=1.6, at=2.6), show("#sc-x", "t", at=.4), drw("#sc", "t", dur=1.2, at=.4),
    note("Vancomycin runs slowly: start it earlier.", "t")]),
 WN("{a}Cefazolin alone misses resistant staphylococci. {c}Vancomycin alone is weaker and misses Gram-negatives. {d}An aminoglycoside adds kidney toxicity without need.",
    [W("a", 0, "Misses **resistant** staphylococci."), W("c", 2, "Weaker; no **Gram-negatives**."), W("d", 3, "**Kidney toxicity** without need.")]),
 R("Take home. {a}A risk of resistant staphylococci: add vancomycin, {b}but keep cefazolin. {answer}A cephalosporin plus a glycopeptide.",
   [("a", "Risk of MRSA: **add vancomycin**"), ("b", "But **keep cefazolin**")],
   "**Cefazolin plus vancomycin**"),
])
