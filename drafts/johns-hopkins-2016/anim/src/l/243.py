from sb import *
import math, random
random.seed(7)

alv = ""
for r in range(6):
    for c in range(7):
        x = 70 + c * 128 + (64 if r % 2 else 0); y = 110 + r * 110
        if math.hypot(x - 270, y - 350) < 120 or math.hypot(x - 660, y - 350) < 130 or x > 850: continue
        alv += f'<circle class="ln-neutral" stroke-width="5" cx="{x}" cy="{y}" r="60"/>'
def ring(cx, cy, r, n, cls, jit=6):
    return "".join(f'<circle class="sysC {cls}" style="stroke-width:2" cx="{cx + r * math.cos(2 * math.pi * i / n) + random.uniform(-jit, jit):.0f}" cy="{cy + r * math.sin(2 * math.pi * i / n) + random.uniform(-jit, jit):.0f}" r="11"/>' for i in range(n))
a1 = ring(270, 350, 84, 7, "a1")
a2 = ring(270, 350, 86, 16, "a2", 4) + ring(270, 350, 108, 12, "a2", 5)
septa = [(150, 230), (118, 300), (120, 410), (160, 480), (250, 500), (350, 490), (420, 420), (430, 300), (380, 220), (290, 190), (200, 200), (70, 350), (210, 560), (330, 570), (470, 360), (450, 230), (100, 500), (60, 250)]
a3 = "".join(f'<circle class="sysC a3" style="stroke-width:2" cx="{x}" cy="{y}" r="11"/>' for x, y in septa)

svg = SVG("0 0 900 900", f"""
  {alv}
  <circle class="ln-accent" style="stroke:#D9584A" stroke-width="20" cx="270" cy="350" r="56"/><circle class="red" cx="270" cy="350" r="44" opacity=".35"/>
  <circle class="ln-sysB" stroke-width="22" cx="660" cy="350" r="70"/>
  <text class="s" x="270" y="360" text-anchor="middle">vessel</text><text class="s" x="660" y="360" text-anchor="middle">airway</text>
  {a1}{a2}{a3}
  <g id="l-b0"><circle class="dot" cx="716" cy="412" r="6"/><path class="lead" d="M716 412 L760 520"/><rect x="596" y="522" width="300" height="48" rx="8" fill="#F3F0EA"/><text class="good" x="746" y="556" text-anchor="middle">B0: airway clean</text></g>
  <g id="g1"><text class="big" x="450" y="770" text-anchor="middle">A1 · minimal</text><text class="s" x="450" y="812" text-anchor="middle">a few cells around a vessel</text></g>
  <g id="g2"><text class="big" x="450" y="770" text-anchor="middle">A2 · mild</text><text class="s" x="450" y="812" text-anchor="middle">a clear cuff around the vessels</text></g>
  <g id="g3"><text class="bad big" x="450" y="770" text-anchor="middle">A3 · moderate</text><text class="s" x="450" y="812" text-anchor="middle">dense cuffs spilling into the alveolar walls</text></g>
  <g id="rx"><rect class="sysA" x="100" y="726" width="700" height="110" rx="55"/><text class="big" x="450" y="796" text-anchor="middle">IV methylprednisolone pulse</text></g>
""")

save(243, "Lung transplant rejection", "49.3", [
 Q("The question. A lung transplant biopsy shows moderate parenchymal rejection, grade A 3, with no bronchiolar inflammation, B 0. What is the most appropriate therapy?",
   "Lung transplant biopsy: **moderate rejection (A3)** with **no bronchiolar inflammation (B0)**.", ask="What is the most appropriate therapy?"),
 A("The correct answer is {reveal}C: an intravenous corticosteroid pulse. {state}Acute cellular rejection of grade A 2 or higher is treated with pulse steroids.",
   ["No treatment", "Two-week course of ATGAM", "Intravenous corticosteroid pulse", "IVIg with or without rituximab", "Basiliximab (anti-CD25 antibody) treatment"], 2,
   "Acute cellular rejection **A2 or higher** is treated with an **IV corticosteroid pulse**."),
 DIV,
 D("Reading the biopsy",
   "{a1}The A grade counts lymphocytes around the small vessels. Grade A 1: a few cells. {a2}A 2: a clear cuff. {a3}A 3: dense cuffs that spill into the alveolar walls. {b}The B grade is the airway; here it is clean. {rx}Pulse steroids clear the infiltrate.",
   svg,
   [show(".a1", "a1", stagger=0.05, note="A = acute rejection around the vessels."), show("#g1"),
    hide("#g1", "a2", dur=0.2), show("#g2", dur=0.3), show(".a2", stagger=0.03),
    hide("#g2", "a3", dur=0.2), show("#g3", dur=0.3), show(".a3", stagger=0.04, note="A3: the infiltrate extends into the alveolar septa."),
    show("#l-b0", "b", note="B = small airways. B0: no lymphocytic bronchiolitis."),
    hide("#g3", "rx", dur=0.2), hide("#l-b0", dur=0.2), show("#rx", pop=True, note="Treated even without symptoms: repeated rejection leads to chronic rejection."),
    to(".a1, .a2, .a3", at=0.8, opacity=0, scale=0.3, transformOrigin="50% 50%", dur=0.9, stagger=0.02)]),
 TB("The right drug for the right rejection",
    "{a}Steroid-resistant rejection: antithymocyte globulin. {b}Antibody-mediated rejection: I V I G, with or without rituximab. {c}Basiliximab is for induction, not for treatment.",
    ["Situation", "Therapy"],
    [ROW(["Cellular rejection, A2 or higher", "{+IV corticosteroid pulse+}"], None, True), ROW(["Steroid-resistant", "Antithymocyte globulin"], "a"),
     ROW(["Antibody-mediated", "IVIg, with or without rituximab"], "b"), ROW(["Induction at transplant", "Basiliximab (anti-CD25)"], "c")]),
 R("Take home. {a}A is for the vessels, B is for the bronchioles. {answer}Grade A 3, B 0: an intravenous steroid pulse.",
   [("a", "**A** = perivascular infiltrate, **B** = bronchioles")],
   "C · **Intravenous corticosteroid pulse**"),
])
