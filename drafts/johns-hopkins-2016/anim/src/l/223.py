from sb import *

def v(d, w, cls="", gid=""):
    i = f' id="{gid}"' if gid else ""
    c = f' class="{cls}"' if cls else ""
    return f'<path{i}{c} d="{d}" fill="none" stroke="#E8EEF5" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def ghost(d, w):
    return f'<path d="{d}" fill="none" stroke="#262B34" stroke-width="{w}" stroke-linecap="round"/>'
TRUNK = "M830 380 C720 380 630 370 560 360"
UP = ["M560 360 C500 320 440 250 400 170", "M470 268 C420 250 360 240 310 250", "M430 210 C420 160 440 120 470 92", "M400 170 C360 150 320 132 280 142"]
UPW = [26, 12, 11, 11]
MA, NECK, MB = "M560 362 C520 366 480 372 456 376", "M456 376 L430 380", "M430 380 C390 386 350 394 320 400"
MS = ["M362 392 C330 420 300 440 262 450", "M330 398 C290 390 260 380 228 382"]
LOW = "M560 362 C540 430 522 500 502 556"
LOWG = ["M502 556 C480 620 440 680 400 730", "M470 640 C430 650 390 650 350 640", "M440 690 C420 720 420 750 430 782"]
CUT, CUTG = "M542 440 C562 470 578 496 588 522", "M588 522 C600 560 608 600 612 640"

svg = SVG("160 60 700 760", f"""
  {ghost(TRUNK, 46)}{"".join(ghost(d, w) for d, w in zip(UP, UPW))}{ghost(MA, 22)}{ghost(MB, 26)}{"".join(ghost(d, 10) for d in MS)}
  {ghost(LOW, 30)}{ghost(LOWG[0], 24)}{ghost(LOWG[1], 10)}{ghost(LOWG[2], 10)}{ghost(CUT, 15)}{ghost(CUTG, 14)}
  {v(TRUNK, 46, gid="trunk")}
  {"".join(v(d, w, "up") for d, w in zip(UP, UPW))}
  {v(MA, 22, "mid")}{v(NECK, 6, "mid")}{v(MB, 28, "mid")}{"".join(v(d, 10, "mid") for d in MS)}
  <path id="webl" d="M442 362 L446 396" fill="none" stroke="#0E0D0C" stroke-width="5" stroke-linecap="round"/>
  {v(LOW, 30, gid="low")}
  {v(CUT, 15, gid="cutv")}
  <path id="cath" d="M860 398 C780 394 700 386 640 378" fill="none" stroke="#FFD166" stroke-width="5" stroke-linecap="round"/>
  <text class="mono" x="800" y="340" text-anchor="middle" style="font-size:22px">CATHETER</text>
  <g id="l-n"><text class="good" x="176" y="304">Fills to the</text><text class="good" x="176" y="340">periphery</text></g>
  <g id="l-w"><text class="bad" x="444" y="446" text-anchor="middle">Web</text><path class="lead bad" d="M444 414 L444 400"/></g>
  <g id="l-p"><text class="bad" x="460" y="566" text-anchor="end">Pouch</text><path class="lead bad" d="M466 558 L486 556"/></g>
  <g id="l-c"><text class="bad" x="620" y="540">Cut-off</text></g>
  <g id="l-x"><text class="s" x="300" y="720" text-anchor="middle" style="font-size:25px">no flow beyond</text></g>
""")

save(223, "Chronic thromboembolic disease", "45.3", [
 Q("The question. Which of these is the gold standard for diagnosing chronic thromboembolic pulmonary hypertension?",
   "Which of the following is the **gold standard** for diagnosing **CTEPH**?"),
 A("The correct answer is {reveal}C: pulmonary angiography. {state}Pulmonary angiography confirms the diagnosis, and shows whether the disease is operable.",
   ["Pulmonary function testing", "Ventilation-perfusion scan", "Pulmonary angiography", "Transesophageal echocardiography", "CT angiography"], 2,
   "**Pulmonary angiography** is the gold standard for diagnosing CTEPH and judging operability."),
 DIV,
 D("Reading the angiogram",
   "{inj}Contrast is injected straight into the pulmonary artery. {norm}A healthy branch fills out to the edge of the lung. {web}Chronic clot shows as webs and bands, {pouch}as pouches where an artery ends blindly, {cut}and as abrupt cut-offs. The angiogram shows where the disease starts, and so whether the surgeon can reach it.",
   svg,
   [show("#cath", "inj", note="Contrast is injected straight into the pulmonary artery."), drw("#trunk", dur=1.0, at=0.3),
    drw(".up", "norm", dur=0.9, stagger=0.3, note="A healthy branch fills out to the edge of the lung."), show("#l-n", at=1.0),
    drw(".mid", "web", dur=0.5, stagger=0.3, note="A web or band: a tight ring, with dilation beyond it."), show("#webl", at=0.4), show("#l-w", at=0.8),
    drw("#low", "pouch", dur=1.0, note="A pouch: the artery ends blindly."), show("#l-p", at=0.9), show("#l-x", at=1.2),
    drw("#cutv", "cut", dur=0.7, note="An abrupt cut-off. The pattern tells the surgeon what can be reached."), show("#l-c", at=0.6)]),
 F("A real angiogram", "{pch}Here the lower lobe artery ends in a pouch, {up}while the upper lobe still fills.",
   "lib:images/shields-thoracic/fig-79.4.jpg", "Shields' General Thoracic Surgery, Fig. 79.4",
   [M("ring", "pch", x=0.25, y=0.7, r=0.075, label="Pouch defect", tone="bad", side="bottom"),
    M("pointer", "up", x=0.22, y=0.3, label="Upper lobe fills", side="top")],
   crop={"x": 0, "y": 0, "w": 0.49, "h": 1}),
 WN("{b}A ventilation-perfusion scan is the best screening test: if it is normal, CTEPH is practically excluded. {e}CT angiography can miss webs in the smaller branches.",
   [W("b", 1, "The best screening test, not the gold standard"), W("e", 4, "Can miss webs and bands in small branches")]),
 R("Take home. {a}Screen with a V/Q scan; {b}confirm, and plan surgery, with angiography. {answer}Pulmonary angiography is the gold standard.",
   [("a", "**Screen** with a V/Q scan"), ("b", "**Confirm** and plan surgery with angiography")],
   "C · **Pulmonary angiography** is the gold standard"),
])
