from sb import *

heart = """
  <g id="heart">
    <path class="ln-neutral" stroke-width="34" stroke-linecap="round" d="M-34 -150 L-40 -214"/>
    <path class="ln-neutral" stroke-width="30" stroke-linecap="round" d="M34 -150 L46 -208"/>
    <path class="artery" style="stroke-width:20" d="M-92 -112 L-140 -126 M-96 -62 L-142 -54 M92 -112 L140 -126 M96 -62 L142 -54"/>
    <path class="muscle" d="M-112 -22 C-132 84 -62 192 0 232 C72 190 132 88 112 -22 Z"/>
    <path class="shade" d="M0 232 C72 190 132 88 112 -22 L60 -22 C74 70 40 170 0 232 Z"/>
    <path class="wall" d="M-96 -122 C-96 -156 96 -156 96 -122 L102 -30 C60 -4 -60 -4 -102 -30 Z"/>
    <path id="hole" fill="url(#hatch)" stroke="#8E2B1A" stroke-width="3" d="M-22 -122 C10 -140 52 -118 54 -84 C56 -52 22 -34 -8 -44 C-40 -54 -50 -104 -22 -122 Z"/>
    <path id="patch" class="sysA" d="M-22 -122 C10 -140 52 -118 54 -84 C56 -52 22 -34 -8 -44 C-40 -54 -50 -104 -22 -122 Z"/>
    <path id="sut" class="suture" stroke-dasharray="7 9" d="M-22 -122 C10 -140 52 -118 54 -84 C56 -52 22 -34 -8 -44 C-40 -54 -50 -104 -22 -122 Z"/>
    <path id="tumor" class="accent" d="M-10 -112 C8 -126 40 -112 40 -86 C42 -62 16 -50 -2 -58 C-26 -66 -30 -98 -10 -112 Z"/>
    <path id="margin" class="line" stroke-dasharray="9 9" d="M-22 -122 C10 -140 52 -118 54 -84 C56 -52 22 -34 -8 -44 C-40 -54 -50 -104 -22 -122 Z"/>
  </g>"""

svg = SVG("0 0 900 910", f"""
  <text class="mono" x="230" y="64" text-anchor="middle">IN THE CHEST</text>
  <text class="mono" x="670" y="64" text-anchor="middle">ON THE BENCH</text>
  <rect class="panel" x="24" y="92" width="412" height="760" rx="170"/>
  <rect class="panel" x="464" y="92" width="412" height="760" rx="40"/>
  <text class="s" x="230" y="896" text-anchor="middle">seen from behind</text>
  <text class="s" x="670" y="896" text-anchor="middle">cold, still, every wall in reach</text>
  <g transform="translate(230 530) scale(1.3)">{heart}</g>
  <g id="l-tum"><circle class="dot" cx="250" cy="400" r="6"/><path class="lead" d="M250 400 L250 196"/><text class="bad" x="230" y="176" text-anchor="middle">Sarcoma, back wall</text></g>
  <g id="l-pat"><circle class="dot" cx="690" cy="400" r="6"/><path class="lead" d="M690 400 L690 196"/><text class="hl" x="670" y="176" text-anchor="middle">Pericardial patch</text></g>
""")

save(239, "Cardiac sarcoma", "48.4", [
 Q("The question. Which therapy for cardiac sarcoma is associated with the longest survival?",
   "Which therapy for **cardiac sarcoma** is associated with the **longest survival**?"),
 A("The correct answer is {reveal}D: resection using the autotransplantation technique. {state}Complete resection gives the longest survival, and autotransplantation makes it possible.",
   ["Chemotherapy with doxorubicin, paclitaxel and gemcitabine", "Radiation therapy alone", "Radiation therapy with chemotherapy",
    "Resection using the autotransplantation technique", "Surgical debulking to relieve mitral orifice obstruction"], 3,
   "**Complete resection** by cardiac **autotransplantation** gives the longest survival."),
 DIV,
 D("Out, repaired, back in",
   "{tum}A sarcoma of the left atrium often sits on its back wall, where the surgeon cannot reach it. {out}So the heart is taken out of the chest. {cut}On the bench, the tumour is cut out with clear margins. {patch}The atrium is rebuilt with a pericardial patch, {back}and the heart is sewn back in.",
   svg,
   [pulse("#tumor", "tum", times=2, scale=1.25, note="Posterior left atrium: out of reach inside the chest."), show("#l-tum"),
    hide("#l-tum", "out", dur=0.3),
    to("#heart", x=338, dur=1.5, ease="power2.inOut", note="1. The heart is explanted."),
    drw("#margin", "cut", dur=0.9, note="2. The tumour is excised with clear margins."),
    to("#tumor", at=1.0, y=-150, x=90, rotation=40, opacity=0, dur=0.9), show("#hole", at=1.0, dur=0.3), hide("#margin", at=1.6, dur=0.3),
    show("#patch", "patch", pop=True, note="3. The atrium is rebuilt with pericardium."), drw("#sut", at=0.3, dur=0.9), show("#l-pat", at=0.4),
    hide("#l-pat", "back", dur=0.3), to("#heart", x=0, dur=1.5, ease="power2.inOut", note="4. The same heart is reimplanted: an autotransplant.")],
   hidden=["#hole"]),
 WN("{a}Chemotherapy {b}and radiation, alone or together, only palliate. {c}Debulking leaves tumour behind and gives short relief.",
    [W("a", 0, "Palliative: does not remove the tumour"), W("b", 2, "Palliative, alone or combined"), W("c", 4, "Tumour is left behind: brief relief only")]),
 R("Take home. {a}Survival in cardiac sarcoma depends on complete resection. {answer}Autotransplantation gives the longest survival.",
   [("a", "Survival depends on **complete resection**")],
   "D · Resection by **autotransplantation**"),
])
