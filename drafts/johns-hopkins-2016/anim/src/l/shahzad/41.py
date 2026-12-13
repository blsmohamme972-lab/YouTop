from sb import *
from atlas import *

LA = "M100 690 C150 690 190 650 230 680 C260 700 300 700 330 698 C450 690 560 660 650 694 C700 704 800 700 940 700"
LV = "M100 720 L300 720 C330 718 350 600 380 495 C400 380 460 300 520 310 C560 330 580 450 600 520 C620 620 640 712 660 720 L940 720"
AO = "M100 460 C200 480 300 490 380 495 C420 380 470 330 520 340 C560 356 580 410 600 440 L608 424 C660 444 800 470 940 480"
EK = "M100 200 L180 200 Q200 180 220 200 L270 200 L280 214 L292 120 L304 230 L312 200 L420 200 Q460 160 500 200 L940 200"
dot = lambda i, x, y, c: f'<circle id="{i}" cx="{x}" cy="{y}" r="16" fill="{c}" stroke="#FBF9F4" stroke-width="4"/>'
svg = SVG("40 80 960 860", DEFS + f"""
  <rect id="ivc" x="318" y="140" width="62" height="640" fill="#E6B94F" opacity=".3"/>
  <path id="ek" d="{EK}" fill="none" stroke="#25282D" stroke-width="5"/>
  <path id="ao" d="{AO}" fill="none" stroke="#25282D" stroke-width="6"/><path id="lv" d="{LV}" fill="none" stroke="#C0392B" stroke-width="7"/><path id="la" d="{LA}" fill="none" stroke="#5B6EBA" stroke-width="6"/>
  <text class="s" x="950" y="486" text-anchor="end">aorta</text><text class="s" x="950" y="760" text-anchor="end">left ventricle · left atrium</text>
  {dot("mc", 318, 702, "#C0392B")}{dot("ao1", 380, 495, "#25282D")}
  {lab("l-q", 330, 120, ["QRS"], cls="s")}
  {lab("l-m", 60, 820, ["LV above LA: the mitral valve closes (S1)"], (318, 702), "bad", frm=(200, 800))}
  {lab("l-i", 660, 580, ["all valves shut:", "pressure rises,", "volume fixed"], cls="hl", lh=34)}
  {lab("l-a", 420, 260, ["LV above aorta:", "the aortic valve opens"], (380, 495), "", frm=(416, 270), lh=34)}
""")

save(41, "Cardiac cycle", "41", [
 Q("The question. When does the mitral valve close during the cardiac cycle?",
   "When does the **mitral valve close** in the cardiac cycle?"),
 A("The correct answer is {reveal}B. {state}In the isovolumetric contraction phase.",
   ["Atrial contraction phase", "Isovolumetric contraction phase", "Rapid ejection phase", "Isovolumetric relaxation phase", "Reduced filling phase"], 1,
   "The mitral valve closes at the start of **isovolumetric contraction**."),
 DIV,
 D("The moment it shuts",
   "{q}The Q R S complex starts ventricular contraction. {m}Within moments, left ventricular pressure rises above left atrial pressure, and the mitral valve closes. That is the first heart sound. {i}The aortic valve is still shut, so every valve is closed: pressure climbs fast while the volume stays the same. This is isovolumetric contraction. {a}It ends when ventricular pressure passes aortic pressure, and the aortic valve opens.",
   svg,
   [drw("#ek", "q", dur=1.4, ease="none", note="Ventricular depolarisation begins contraction."), show("#l-q", at=1.0), drw("#la", at=0.4, dur=1.4), drw("#ao", at=0.6, dur=1.4), drw("#lv", at=0.8, dur=1.6),
    show("#mc", "m", pop=True, note="LV pressure exceeds LA pressure: the mitral valve closes; S1."), show("#l-m", at=0.3), pulse("#mc", at=0.8, times=2, scale=1.4),
    show("#ivc", "i", opacity=0.3, dur=0.6, note="Isovolumetric contraction: all valves closed, maximal dP/dt."), show("#l-i", at=0.4),
    show("#ao1", "a", pop=True, note="LV pressure exceeds aortic pressure: ejection begins."), show("#l-a", at=0.3)],
   hidden=["#ek", "#la", "#ao", "#lv", "#mc", "#ao1", "#ivc", "#l-q", "#l-m", "#l-i", "#l-a"]),
 P("Valve by valve",
   "{a}Mitral closes: isovolumetric contraction begins. {b}Aortic opens: ejection. {c}Aortic closes: isovolumetric relaxation. {d}Mitral opens: filling, ended by atrial contraction.",
   [I("a", "Mitral **closes** · isovolumetric contraction", tone="good"), I("b", "Aortic **opens** · ejection"), I("c", "Aortic **closes** · isovolumetric relaxation"), I("d", "Mitral **opens** · filling")]),
 R("Take home. {a}The first heart sound is the mitral closing. {answer}The mitral valve closes in the isovolumetric contraction phase.",
   [("a", "S1 = **AV valves close**")],
   "B · **Isovolumetric contraction**"),
])
