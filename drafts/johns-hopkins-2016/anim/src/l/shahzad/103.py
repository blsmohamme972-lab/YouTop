from sb import *
from atlas import *

WPW = "M-150 1030 l60 0 q10 -14 20 0 l14 0 q12 -6 18 -40 l8 -40 l10 90 l6 -10 l40 0 q30 -30 60 0 l60 0 q10 -14 20 0 l14 0 q12 -6 18 -40 l8 -40 l10 90 l6 -10 l40 0 q30 -30 60 0 l60 0 q10 -14 20 0 l14 0 q12 -6 18 -40 l8 -40 l10 90 l6 -10 l40 0 q30 -30 60 0 l40 0"
svg = SVG("-190 40 1120 1080", heart() + f"""
  <path id="atr" d="M236 520 C250 580 280 640 320 690 L430 690 L420 520 Z" fill="#B9C3DE" opacity=".8"/>
  <path id="sail" d="M410 500 C380 560 360 620 380 700" fill="none" stroke="#8C7A46" stroke-width="16" stroke-linecap="round"/>
  <path id="sail2" d="M410 500 C380 560 360 620 380 700" fill="none" stroke="#F1E6CB" stroke-width="10" stroke-linecap="round"/>
  <path id="acc" d="M206 470 C200 500 210 540 240 560" fill="none" stroke="#E8B23A" stroke-width="12" stroke-linecap="round"/>
  <path id="loop" d="M420 470 C440 560 460 640 440 720 C380 700 300 640 240 560 C210 520 200 490 210 460 C260 440 360 440 420 470" fill="none" stroke="none"/>
  <g id="ecg"><rect x="-170" y="950" width="620" height="130" rx="14" fill="#FBF9F4" stroke="#8F8A80" stroke-width="3"/><path d="{WPW}" fill="none" stroke="#C0392B" stroke-width="4"/></g>
  {lab("l-d", -170, 110, ["The tricuspid leaflets", "are displaced down", "into the ventricle"], (380, 620), "", frm=(100, 200))}
  {lab("l-a", -170, 110, ["part of the ventricle", "becomes atrium; the", "rest works poorly"], (330, 640), "bad", frm=(100, 200))}
  {lab("l-p", -170, 110, ["Extra pathways cross", "the ring: a circuit", "for tachycardia"], (210, 500), "hl", frm=(100, 200))}
""")

save(103, "Ebstein anomaly", "103", [
 Q("The question. Which congenital heart disorder has the highest incidence of Wolff-Parkinson-White syndrome?",
   "Which congenital lesion has the **highest incidence of WPW**?"),
 A("The correct answer is {reveal}D. {state}Ebstein anomaly.",
   ["Tetralogy of Fallot", "Double outlet right ventricle", "Hypoplastic heart", "Ebstein anomaly", "Interrupted aortic arch"], 3,
   "**Ebstein anomaly**."),
 DIV,
 D("A valve displaced, a pathway added",
   "{d}In Ebstein's anomaly, the septal and posterior leaflets of the tricuspid valve are displaced down into the right ventricle; the anterior leaflet is large and sail-like. {a}Part of the right ventricle becomes atrium, and the rest works poorly. {p}Accessory pathways are frequent. They bypass the atrioventricular node, and give a circuit for re-entrant tachycardia.",
   svg,
   [to("#tv", "d", y=140, dur=1.6, note="Apical displacement of the septal and posterior leaflets; sail-like anterior leaflet."), show("#sail, #sail2", at=0.6, dur=0.6), show("#l-d", at=0.3),
    show("#atr", "a", opacity=0.8, dur=0.8, note="Atrialised right ventricle."), hide("#l-d", dur=0.2), show("#l-a", at=0.3),
    show("#acc", "p", pop=True, note="Accessory pathways (RV free wall, posterior septum): WPW."), flow("#loop", at=0.5, count=3, dur=2.2, color="#E8B23A", r=10), show("#ecg", at=1.0), hide("#l-a", dur=0.2), show("#l-p", at=0.3)],
   hidden=["#atr", "#sail", "#sail2", "#acc", "#ecg", "#l-d", "#l-a", "#l-p"]),
 P("How the circuit runs",
   "{a}The tachycardia uses the node in one direction, and the accessory pathway in the other. {b}On the resting ECG, early conduction down the pathway shows as a short PR and a slurred delta wave.",
   [I("a", "Node one way, **pathway** the other: re-entry", tone="bad", icon="alert"), I("b", "Short PR, **delta wave**")]),
 R("Take home. {a}Ebstein's anomaly brings accessory pathways. {answer}It has the highest incidence of WPW.",
   [("a", "Ebstein: **WPW** in the RV free wall and posterior septum")],
   "D · **Ebstein anomaly**"),
])
