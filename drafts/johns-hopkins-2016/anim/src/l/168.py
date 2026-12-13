from sb import *
from atlas import *

MD = 'class="muscle-dark"'
CH = 'fill="none" stroke="#8C7A4E" stroke-width="3.5" stroke-linecap="round"'
MVP = "M694 448 C690 490 680 514 664 534 C676 506 682 480 680 448 Z"
THK = "M694 448 C694 496 690 524 660 546 C664 510 668 482 666 448 Z"
BIL = "M694 448 C700 410 680 384 644 386 C662 402 668 424 666 448 Z"
FLA = "M694 448 C690 400 670 366 640 350 C654 380 664 414 666 448 Z"
svg = SVG("-170 40 1100 920", heart() + f"""
  <path {MD} d="M690 668 C672 650 650 632 640 612 C640 660 644 706 656 744 Z"/><path {MD} d="M618 806 C610 776 600 744 594 716 C584 750 578 800 578 842 Z"/>
  <path {CH} d="M594 716 L634 552"/><path id="c1" {CH} d="M640 612 L664 534"/><path id="c2" {CH} d="M640 612 L672 500"/>
  <path id="jet" d="M640 700 C640 600 650 500 652 440 C654 390 670 340 700 322" fill="none" stroke="none"/>
  <ellipse id="ann" cx="642" cy="448" rx="56" ry="12" fill="none" stroke="#C98A1B" stroke-width="6" stroke-dasharray="8 8"/>
  {lab("l-m", -150, 130, ["Spongy tissue", "thickens the", "leaflets"], (676, 500), "hl", frm=(60, 190))}
  {lab("l-c", -150, 130, ["...and the chords:", "they stretch"], (656, 560), "hl", frm=(80, 180))}
  {lab("l-p", -150, 640, ["prolapse"], cls="bad big")}
  {lab("l-r", -150, 130, ["A chord ruptures:", "the leaflet flails"], (650, 372), "bad", frm=(90, 180))}
  {lab("l-a", -150, 760, ["the annulus", "dilates too"], cls="hl")}
""")

save(168, "Mitral valve disease", "34.3", [
 Q("The question. Which is correct concerning degenerative mitral insufficiency?",
   "Which is correct concerning **degenerative** mitral insufficiency?"),
 A("The correct answer is {reveal}B. {state}The spongy connective tissue can affect the chordae tendineae.",
   ["There is excessive fibroelastic tissue in the elderly", "The spongy connective tissue can affect the chordae tendineae", "The annulus is not involved", "Most patients with prolapse eventually develop symptoms",
    "Chordal rupture in the elderly: almost always both leaflets"], 1,
   "The **spongy tissue** reaches the **chordae**: they stretch and rupture."),
 DIV,
 D("From leaflet to chord",
   "{m}In myxomatous disease, soft, spongy connective tissue fills the leaflets, and they thicken. {c}The same tissue can invade the chords. Weakened, they stretch, and the leaflet billows back into the atrium: prolapse. {r}Then a chord ruptures, and the leaflet flails. {a}The annulus is involved as well: it dilates, and may calcify.",
   svg,
   [to("#mvp", "m", attr={"d": THK}, dur=1.2, note="Myxomatous degeneration: spongy tissue in the leaflets."), to("#mvp", fill="#E3D3EC", dur=1.2), show("#l-m", at=0.3),
    to("#c1, #c2", "c", stroke="#B79AC8", strokeWidth=6, dur=0.8, note="The chordae are affected too: they elongate."), hide("#l-m", dur=0.2), show("#l-c", at=0.3),
    to("#mvp", at=2.2, attr={"d": BIL}, dur=1.0), to("#c1", at=2.2, attr={"d": "M640 612 L646 388"}, dur=1.0), to("#c2", at=2.2, attr={"d": "M640 612 L674 410"}, dur=1.0), show("#l-p", at=2.8, pop=True),
    to("#mvp", "r", attr={"d": FLA}, dur=0.5, ease="power2.in", note="Chordal rupture: a flail leaflet."), to("#c1", attr={"d": "M642 352 L650 420"}, dur=0.5), hide("#l-c, #l-p", dur=0.2), show("#l-r", at=0.4),
    flow("#jet", at=0.6, until="a", count=6, dur=1.1, color="#C0392B", r=9),
    show("#ann", "a", note="The annulus dilates and may calcify."), to("#ann", at=0.3, attr={"rx": 74}, dur=1.2), show("#l-a", at=0.3)],
   hidden=["#pm", "#ann", "#l-m", "#l-c", "#l-p", "#l-r", "#l-a"]),
 P("Three more facts",
   "{a}Most people with prolapse never develop symptoms. {b}In the elderly, the problem is fibroelastic deficiency: too little tissue, not too much. {c}There, a ruptured chord is usually confined to the posterior leaflet.",
   [I("a", "Most prolapse: **never symptomatic**"), I("b", "Elderly: fibroelastic **deficiency**"), I("c", "Rupture: usually the **posterior** leaflet alone")]),
 R("Take home. {a}Myxomatous tissue does not stop at the leaflet. {answer}The spongy connective tissue can affect the chordae tendineae.",
   [("a", "Leaflets, chords **and** annulus")],
   "B · **It can affect the chordae**"),
])
