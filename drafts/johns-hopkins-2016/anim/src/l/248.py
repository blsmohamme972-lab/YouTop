from sb import *
from parts import *

donor = "".join(f'<g id="dc{i}"><circle class="sysA" cx="{x}" cy="{y}" r="34"/><circle cx="{x}" cy="{y}" r="14" fill="#9A7420"/></g>' for i, (x, y) in enumerate([(330, 640), (450, 700), (570, 640), (390, 760), (520, 770)]))
svg = SVG("0 0 900 940", f"""
  <rect class="panel" x="30" y="70" width="330" height="300" rx="16"/>
  <text class="mono" x="195" y="54" text-anchor="middle">ANTIBODY SCREEN</text>
  <text class="s" x="195" y="118" text-anchor="middle">taken last month</text>
  {antibody(120, 250, "", 0)}{antibody(200, 250, "", 0)}
  <text class="s" x="160" y="300" text-anchor="middle">known antibodies</text>
  <text id="miss" class="bad big" x="290" y="246" text-anchor="middle">?</text>
  <g id="bag"><path class="red" d="M520 80 L740 80 L756 250 C756 290 504 290 504 250 Z"/><path class="line" d="M630 80 L630 40"/><text x="630" y="190" text-anchor="middle" style="fill:#FBF9F4">Transfusion</text></g>
  {antibody(826, 260, "", 0, "ln-accent", ident="newab")}
  <text id="l-new" class="bad" x="826" y="306" text-anchor="middle">new</text>
  <text id="l-new2" class="bad" x="826" y="344" text-anchor="middle">anti-HLA</text>
  <path class="line" d="M230 470 L230 800 C230 860 670 860 670 800 L670 470"/>
  <text class="mono" x="450" y="452" text-anchor="middle">PROSPECTIVE CROSSMATCH</text>
  {donor}
  <text class="s" x="450" y="596" text-anchor="middle">donor lymphocytes</text>
  {antibody(280, 560, "", 0, ident="s1")}{antibody(620, 560, "", 0, ident="s2")}{antibody(450, 500, "", 0, "ln-accent", ident="s3", down=True)}
  <text id="l-ser" class="s" x="110" y="560" text-anchor="middle">recipient</text><text id="l-ser2" class="s" x="110" y="594" text-anchor="middle">serum</text>
  <text id="pos" class="bad big" x="450" y="912" text-anchor="middle">Positive: refuse this donor</text>
""")

save(248, "Heart transplantation", "50.3", [
 Q("The question. A potential heart recipient has had a recent blood transfusion. What is the appropriate strategy before transplantation?",
   "A potential recipient has received a **recent blood transfusion**.", ask="What is the appropriate strategy before transplantation?"),
 A("The correct answer is {reveal}A: perform a prospective crossmatch. {state}A transfusion can raise new antibodies, so the recipient's serum is tested against the donor's cells before the heart is accepted.",
   ["Perform a prospective crossmatch", "Perform a virtual crossmatch", "Wait 2 weeks, perform PRA, and then list for a crossmatch",
    "Accept an appropriate donor and wait for the retrospective crossmatch", "Pretreat with thymoglobulin; adjust immunosuppression by the retrospective crossmatch"], 0,
   "After a recent transfusion, do a **prospective crossmatch** before accepting a heart."),
 DIV,
 D("Why the list is out of date",
   "{l}The antibody screen lists the anti H L A antibodies the patient had when it was taken. {tx}A transfusion since then can raise a new one, that the list does not show. {mix}So the recipient's fresh serum is mixed with the donor's lymphocytes. {pos}If an antibody binds and kills them, the crossmatch is positive, and that heart would be rejected at once.",
   svg,
   [pulse("#miss", "l", times=0, note="A virtual crossmatch compares this list with the donor's HLA type."),
    show("#bag", "tx", pop=True, note="Blood carries foreign HLA: new antibodies can appear."), show("#newab", at=1.0, pop=True), show("#l-new", at=1.0), show("#l-new2", at=1.0), show("#miss", at=1.8, pop=True),
    show("#s1", "mix", note="Prospective: real serum against real donor cells, before the transplant."), show("#s2"), show("#s3"), show("#l-ser"), show("#l-ser2"),
    to("#s1", at=0.5, x=270, y=780, dur=1.0), to("#s2", at=0.5, x=630, y=780, dur=1.0),
    to("#s3", "pos", y=604, dur=0.7, note="A positive crossmatch predicts hyperacute rejection."),
    to("#dc1 circle", at=0.7, fill="#E8472A", stroke="#8E2B1A", dur=0.4), to("#dc1", at=1.1, scale=1.5, opacity=0.25, transformOrigin="50% 50%", dur=0.7), show("#pos", at=1.0)],
   hidden=["#miss"]),
 CMP("Virtual against prospective",
     "{a}A virtual crossmatch is done on paper, and is only as good as the last antibody screen. {b}A prospective crossmatch is done in the laboratory, before the transplant, and catches new antibodies. A retrospective one comes too late.",
     SIDE("a", "Virtual", "sky", ["Listed antibodies against donor HLA type", "Fast, no donor cells needed", "Misses antibodies made since the screen"]),
     SIDE("b", "Prospective", "good", ["Recipient serum + donor lymphocytes", "Before the heart is accepted", "Right after transfusion or in sensitised patients"])),
 R("Take home. {a}Transfusion, pregnancy and assist devices sensitise. {answer}After a recent transfusion: a prospective crossmatch.",
   [("a", "Transfusion can raise **new anti-HLA antibodies**")],
   "A · **Prospective crossmatch**"),
])
