from sb import *

svg = SVG("0 0 900 900", """
  <text class="mono" x="200" y="50" text-anchor="middle">DONOR GRAFT</text>
  <text class="mono" x="660" y="50" text-anchor="middle">RECIPIENT</text>
  <path class="guide" d="M410 80 L410 640"/>
  <g id="cell"><rect class="sysA" x="90" y="150" width="220" height="150" rx="34"/><circle cx="200" cy="225" r="34" fill="#9A7420"/></g>
  <g id="deb">
    <path class="sysA frag" d="M100 160 L190 160 L170 220 L96 214 Z"/><path class="sysA frag" d="M200 158 L300 164 L296 222 L190 226 Z"/>
    <path class="sysA frag" d="M96 230 L176 236 L186 296 L104 290 Z"/><path class="sysA frag" d="M200 240 L300 236 L292 292 L204 296 Z"/>
  </g>
  <text id="l-cell" class="s" x="200" y="350" text-anchor="middle">donor cell</text>
  <text id="l-deb" class="hl" x="200" y="350" text-anchor="middle">dies: debris</text>

  <g id="apc">
    <path class="sysC" d="M560 150 C660 120 790 170 800 280 C808 370 730 430 640 420 C560 412 500 350 505 270 C508 215 520 170 560 150 Z"/>
    <path class="sysC" style="stroke:none" d="M505 270 C470 250 450 262 436 250 C452 290 480 300 510 300 Z"/>
    <circle cx="670" cy="270" r="44" fill="#4C5795"/>
  </g>
  <text x="655" y="112" text-anchor="middle">Recipient's own APC</text>
  <g id="mhc"><rect class="sysB" x="622" y="412" width="76" height="62" rx="10"/><text x="660" y="455" text-anchor="middle" style="font-size:30px; fill:#FBF9F4">II</text></g>
  <path id="pep" class="sysA" d="M642 474 L678 474 L672 500 L648 500 Z"/>
  <g id="l-mhc"><circle class="dot" cx="622" cy="444" r="6"/><path class="lead" d="M622 444 L470 470"/><text x="462" y="482" text-anchor="end">its own MHC class II</text></g>

  <g id="tc">
    <circle class="sysC" cx="660" cy="660" r="96"/><circle cx="660" cy="672" r="52" fill="#4C5795"/>
    <rect class="neutral" x="636" y="540" width="48" height="40" rx="8"/>
    <text x="530" y="672" text-anchor="end" class="big">CD4+ T cell</text>
  </g>
  <g id="act"><circle class="ln-accent" cx="660" cy="624" r="118" stroke-width="7"/><circle class="ln-accent" cx="660" cy="624" r="142" stroke-width="4" opacity=".6"/></g>
  <text id="l-act" class="bad" x="660" y="826" text-anchor="middle">activated against the graft</text>
""")

save(241, "Transplant immunology", "49.1", [
 Q("The question. Which statement is true of the indirect pathway of allorecognition?",
   "Which is true regarding the mechanism of the **indirect allorecognition** pathway?"),
 A("The correct answer is {reveal}B. {state}Debris of dead donor cells is eaten by antigen-presenting cells, which show it on M H C class two to C D 4 T cells.",
   ["Donor APCs present nonself antigen on MHC class I and II to CD4+ T cells", "Necrotic nonself debris is phagocytized by APCs and shown on MHC class II to CD4+ T cells",
    "Exosomes carry MHC from donor APCs to recipient APCs", "Necrotic cells coated in complement activate macrophages",
    "Bacterial infection activates TLR on neutrophils"], 1,
   "Indirect: the **recipient's own APCs** show donor debris on **MHC class II** to **CD4+** T cells."),
 DIV,
 D("The indirect pathway",
   "{die}A cell of the graft dies and falls apart. {eat}An antigen-presenting cell of the recipient swallows the debris and cuts it into peptides. {show}It displays a donor peptide on its own M H C class two. {t}A C D 4 T cell reads it, {act}and is activated against the graft.",
   svg,
   [hide("#cell", "die", dur=0.3), hide("#l-cell", dur=0.2), show("#deb", dur=0.2), show("#l-deb", at=0.3),
    to(".frag", at=0.2, x="random(-22, 22)", y="random(-18, 18)", rotation="random(-25, 25)", transformOrigin="50% 50%", dur=0.8, note="Necrotic donor cell: nonself debris."),
    to(".frag", "eat", x=440, y=50, scale=0.25, opacity=0, transformOrigin="50% 50%", dur=1.3, stagger=0.12, ease="power2.in", note="Phagocytosed and processed by the recipient's APC."),
    hide("#l-deb", dur=0.3), pulse("#apc", at=1.2, times=1, scale=1.04),
    show("#mhc", "show", pop=True, note="Donor peptide shown on self MHC class II."), show("#pep", at=0.4, pop=True), show("#l-mhc", at=0.5),
    show("#tc", "t", note="A CD4+ T cell recognises it."), to("#tc", at=0.2, y=-36, dur=0.7),
    show("#act", "act", pop=True, note="T-cell help: antibodies and chronic rejection."), pulse("#act", at=0.4, times=2, scale=1.06), show("#l-act", at=0.3)],
   hidden=["#deb"]),
 CMP("Direct against indirect",
     "{a}Direct: donor antigen-presenting cells, carried in the graft, show intact donor M H C. That is option A. {b}Indirect: recipient cells present donor peptides, for as long as the graft lives. It drives chronic rejection.",
     SIDE("a", "Direct", "sky", ["**Donor** APCs from the graft", "Intact donor MHC, class I and II", "Strong early: acute rejection"]),
     SIDE("b", "Indirect", "hl", ["**Recipient** APCs", "Donor peptide on self MHC II", "Lasts for the graft's life: chronic rejection"])),
 R("Take home. {a}Indirect means the recipient's own cells do the presenting. {answer}Donor debris, on M H C class two, to C D 4 T cells.",
   [("a", "Indirect: the **recipient's own APCs** present")],
   "B · Donor debris shown on **MHC II** to **CD4+** T cells"),
])
