from sb import *
import math

knobs = "".join(f'<circle class="sysA" cx="{300 + 118 * math.cos(math.radians(a)):.0f}" cy="{330 + 118 * math.sin(math.radians(a)):.0f}" r="15"/>' for a in range(0, 360, 30))
crp = "".join(f'<circle class="sysB" cx="{34 * math.cos(math.radians(a)):.0f}" cy="{34 * math.sin(math.radians(a)):.0f}" r="19"/>' for a in range(-90, 270, 72))
def bouquet(n, spread):
    out = ""
    for i in range(n):
        a = math.radians(-90 + (i - (n - 1) / 2) * spread)
        x = 96 * math.cos(a); y = 96 * math.sin(a)
        out += f'<path class="ln-sysB" stroke-width="7" stroke-linecap="round" d="M0 40 L{x:.0f} {y:.0f}"/><circle class="sysB" cx="{x:.0f}" cy="{y:.0f}" r="17"/>'
    return out + '<path class="ln-sysB" stroke-width="11" stroke-linecap="round" d="M0 40 L0 96"/>'

svg = SVG("0 0 900 900", f"""
  <path class="sysC" d="M610 40 C560 200 560 480 620 640 L880 640 L880 40 Z"/>
  <text x="760" y="96" text-anchor="middle" style="fill:#FBF9F4">Host cell</text>
  <circle class="neutral" cx="300" cy="330" r="118"/>{knobs}
  <text class="s" x="300" y="324" text-anchor="middle">microbe</text><text class="s" x="300" y="358" text-anchor="middle">or dead cell</text>
  <g id="l-pat"><circle class="dot" cx="359" cy="228" r="6"/><path class="lead" d="M359 228 L380 150"/><text class="hl" x="250" y="130">Molecular patterns</text></g>

  <g id="crp" transform="translate(150 196)"><g>{crp}</g></g>
  <text id="l-crp" x="150" y="118" text-anchor="middle">CRP</text>
  <g id="mbl" transform="translate(96 392) rotate(72)"><g>{bouquet(3, 34)}</g></g>
  <text id="l-mbl" x="86" y="520" text-anchor="middle">MBL</text>
  <g id="c1q" transform="translate(318 566) rotate(184)"><g>{bouquet(6, 22)}</g></g>
  <text id="l-c1q" x="318" y="728" text-anchor="middle">C1q</text>
  <g id="tlr"><path class="ln-sysA" stroke-width="16" stroke-linecap="round" d="M580 330 L500 330 C470 330 462 300 442 300"/><path class="ln-sysA" stroke-width="16" stroke-linecap="round" d="M500 330 C470 330 462 362 442 362"/></g>
  <text id="l-tlr" x="520" y="276" text-anchor="middle">TLR</text>
  <text id="l-sol" class="s" x="200" y="780" text-anchor="middle">soluble: in the blood</text>
  <text id="l-mem" class="s" x="552" y="400" text-anchor="end">on the cell</text>

  <g id="cox"><rect id="coxb" class="neutral" x="660" y="420" width="190" height="110" rx="30"/><text x="755" y="488" text-anchor="middle">COX-1</text></g>
  <g id="pg"><path class="line" d="M755 400 L755 250"/><path class="line" d="M737 276 L755 250 L773 276"/>
    <text class="s" x="755" y="578" text-anchor="middle" style="fill:#FBF9F4">arachidonic acid</text>
    <text x="755" y="222" text-anchor="middle" style="fill:#FBF9F4">prostaglandins</text></g>
  <text id="l-cox" class="bad big" x="450" y="850" text-anchor="middle">COX-1: an enzyme, not a receptor</text>
""")

save(242, "Innate immunity", "49.2", [
 Q("The question. Which of these is not a pattern recognition receptor of the innate immune system?",
   "Which of the following is **not** a **pattern recognition receptor** of the innate immune system?"),
 A("The correct answer is {reveal}C: cyclo-oxygenase 1. {state}It is an enzyme that makes prostaglandins. It recognises nothing.",
   ["CRP", "MBL", "Cyclooxygenase 1 (COX-1)", "Complement C1q", "TLR1"], 2,
   "**COX-1** is an enzyme that makes prostaglandins, **not** a pattern recognition receptor."),
 DIV,
 D("The lookouts of innate immunity",
   "{m}Microbes and damaged cells carry molecular patterns. {s}Pattern recognition receptors bind them, with no earlier exposure. In the blood: C-reactive protein, mannose-binding lectin and C 1 q. {t}On the cell: the Toll-like receptors. {c}Cyclo-oxygenase 1 binds none of this. Inside the cell, it turns arachidonic acid into prostaglandins.",
   svg,
   [pulse(".sysA", "m", times=1, scale=1.3, stagger=0.03, note="Patterns shared by microbes, or released by damaged cells."), show("#l-pat"),
    hide("#l-pat", "s", dur=0.3), show("#crp", pop=True, note="Soluble receptors: CRP, MBL and C1q."), show("#l-crp"), show("#mbl", at=1.1, pop=True), show("#l-mbl", at=1.1),
    show("#c1q", at=2.2, pop=True), show("#l-c1q", at=2.2), show("#l-sol", at=2.4),
    drw("#tlr path", "t", dur=0.6, note="Membrane receptors: the Toll-like receptors."), show("#l-tlr"), show("#l-mem"),
    to("#coxb", "c", fill="#E8472A", stroke="#8E2B1A", dur=0.5, note="COX-1 recognises no pattern: it is an enzyme."), pulse("#cox", times=1, scale=1.08),
    show("#pg", at=1.2), show("#l-cox", at=1.6)]),
 TB("What each one does",
    "{a}C-reactive protein and C 1 q start the classical complement pathway. {b}Mannose-binding lectin starts the lectin pathway. {c}Toll-like receptors signal the cell to release cytokines.",
    ["Receptor", "On binding a pattern"],
    [ROW(["CRP", "Opsonises; activates complement through C1q"], "a"), ROW(["C1q", "Starts the classical complement pathway"]),
     ROW(["MBL", "Starts the lectin complement pathway"], "b"), ROW(["TLR", "Signals the cell: inflammatory cytokines"], "c"),
     ROW(["COX-1", "{-Not a receptor: makes prostaglandins-}"], None, True)]),
 R("Take home. {a}Pattern recognition receptors are the lookouts of innate immunity. {answer}Cyclo-oxygenase 1 is not one of them.",
   [("a", "CRP, MBL, C1q and TLR **recognise patterns**")],
   "C · **COX-1** is an enzyme, not a receptor"),
])
