from sb import *
from atlas import *

def chrom(x, y, ident, band=False):
    b = f'<rect x="{x - 26}" y="{y + 40}" width="52" height="26" rx="6" fill="#C0392B"/>' if band else ""
    return (f'<g id="{ident}"><rect x="{x - 26}" y="{y - 150}" width="52" height="140" rx="26" fill="#AEBBEC" stroke="#3F4D94" stroke-width="4"/>'
            f'<rect x="{x - 26}" y="{y + 10}" width="52" height="170" rx="26" fill="#AEBBEC" stroke="#3F4D94" stroke-width="4"/>{b}'
            f'<circle cx="{x}" cy="{y}" r="14" fill="#3F4D94"/></g>')
REC = lambda x, c, t: (f'<rect x="{x}" y="470" width="34" height="250" rx="14" fill="{c}" stroke="#25282D" stroke-width="3"/>'
                       f'<text class="s" x="{x + 17}" y="770" text-anchor="middle">{t}</text>')
svg = SVG("40 120 1160 760", chrom(200, 500, "c1") + chrom(340, 500, "c2", True) + f"""
  <text class="s" x="270" y="760" text-anchor="middle">two copies</text>
  <rect x="520" y="560" width="620" height="60" fill="#F2DDB0" stroke="#A8935F" stroke-width="4"/>
  <text class="s" x="530" y="660">cell membrane</text>
  <g id="rc">{REC(760, "#7F92D6", "1")}{REC(820, "#E6B94F", "2")}{REC(980, "#7F92D6", "1")}{REC(1040, "#E6B94F", "2")}<text class="s" x="920" y="810" text-anchor="middle">TGF-β receptors</text></g>
  <g id="lig"><circle cx="807" cy="420" r="22" fill="#2F7D5B"/><circle cx="1027" cy="420" r="22" fill="#2F7D5B"/></g>
  <path id="x" d="M960 440 L1100 580 M1100 440 L960 580" stroke="#C0392B" stroke-width="12" stroke-linecap="round"/>
  {lab("l-g", 470, 200, ["one faulty copy is enough:", "heterozygous, autosomal", "dominant"], (340, 553), "bad", frm=(464, 194))}
  {lab("l-r", 470, 200, ["the faulty genes code", "for the TGF-β receptors,", "type 1 or type 2"], cls="hl")}
""")

TW = lambda x0: f"M{x0} 120 C{x0 - 40} 80 {x0 + 40} 40 {x0} 0 C{x0 - 40} -40 {x0 + 40} -80 {x0} -110"
svg2 = SVG("-60 -150 1200 1070", ext() + f"""
  <g id="tw">{tube(TW(500), 18, "art", cap="round")}{tube(TW(588), 18, "art", cap="round")}{tube(TW(668), 18, "art", cap="round")}</g>
  <ellipse id="ane" cx="440" cy="400" rx="70" ry="86" fill="#E7887A" stroke="#8C2B21" stroke-width="5"/>
  {lab("l-t", 820, -90, ["twisted neck arteries:", "the most consistent", "vascular finding"], (668, -60), "bad", frm=(814, -96))}
  {lab("l-a", 820, -90, ["aneurysm at the root;", "it dissects at SMALLER", "diameters than Marfan:", "operate earlier"], (480, 400), "bad", frm=(814, -96))}
""")

save(183, "Loeys-Dietz syndrome", "183", [
 Q("The question. Loeys-Dietz syndrome is a syndromic form of thoracic aortic aneurysm. Which statement about it is correct?",
   "Which is correct about **Loeys-Dietz syndrome**?"),
 A("The correct answer is {reveal}B. {state}It is caused by heterozygous mutations in the genes for transforming growth factor beta receptor 1 or 2.",
   ["Autosomal recessive", "Heterozygous mutations of TGF-β receptor 1 or 2", "Type 1 lacks the typical facial features",
    "Dissects at larger diameters than Marfan", "Arch enlargement is the most consistent finding"], 1,
   "Heterozygous **TGF-β receptor 1 or 2** mutations."),
 DIV,
 D("One faulty copy",
   "{g}Loeys-Dietz syndrome needs only one faulty copy of a gene: it is heterozygous, and autosomal dominant. {r}The faulty genes code for the receptors of transforming growth factor beta, type 1 or type 2, and the signal goes wrong.",
   svg,
   [show("#c1", "g", dur=0.5), show("#c2", at=0.3, dur=0.5, note="Heterozygous: autosomal dominant."), show("#l-g", at=0.6),
    show("#rc", "r", dur=0.6, note="Mutations in TGFBR1 or TGFBR2."), show("#lig", at=0.6, dur=0.4), to("#lig", at=0.8, y=60, dur=1.0), show("#x", at=1.8, pop=True), hide("#l-g", dur=0.2), show("#l-r", at=0.3)],
   hidden=["#c1", "#c2", "#rc", "#lig", "#x", "#l-g", "#l-r"]),
 D("Twisted, and early to tear",
   "{t}Tortuous arteries, especially in the neck, are the most consistent vascular finding. {a}Aneurysms form at the aortic root, and they dissect at smaller diameters than in Marfan syndrome, so surgery is advised earlier.",
   svg2,
   [drw("#tw path", "t", dur=1.6, note="Arterial tortuosity, especially of the neck vessels."), show("#l-t", at=0.6),
    show("#ane", "a", dur=0.4), to("#ane", at=0.1, scale=1.25, svgOrigin="440 400", dur=1.2, note="Aortic root aneurysm; dissection at smaller diameters than Marfan."), hide("#l-t", dur=0.2), show("#l-a", at=0.3)],
   hidden=["#ane", "#l-t", "#l-a"]),
 P("The type 1 face", "{a}Type 1 has the typical face: wide-set eyes, {b}a cleft palate or split uvula, {c}and early fused skull sutures.",
   [I("a", "**Hypertelorism**"), I("b", "**Cleft palate** or bifid uvula"), I("c", "**Craniosynostosis**")]),
 R("Take home. {a}Twisted neck arteries, a root aneurysm that tears early. {answer}Heterozygous mutations of the TGF-β receptor 1 or 2 genes.",
   [("a", "Dominant · tortuous arteries · **early** dissection")],
   "B · **TGFBR1 / TGFBR2**, heterozygous"),
])
