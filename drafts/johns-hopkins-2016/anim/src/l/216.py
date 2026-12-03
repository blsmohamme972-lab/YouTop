from sb import *

FAST = "M96 490 L150 490 L155 160 L167 206 C210 200 270 220 300 252 C330 300 345 470 372 490 L430 490"
NODAL = "M490 400 L566 340 C586 320 600 222 616 206 C644 200 672 340 700 400 L776 340 C796 320 810 222 826 206 C836 202 846 220 852 240"
svg = SVG("0 70 900 580", f"""
  <path class="axis" d="M88 130 L88 530"/>
  <g class="guide"><path id="g90" d="M88 490 L860 490"/><path id="g60" d="M88 400 L860 400"/><path d="M88 220 L860 220"/></g>
  <text class="s" x="78" y="230" text-anchor="end" style="font-size:24px">0</text>
  <text id="n60" class="s" x="78" y="410" text-anchor="end" style="font-size:24px">−60</text>
  <text id="n90" class="s" x="78" y="500" text-anchor="end" style="font-size:24px">−90</text>
  <text class="mono" x="88" y="112" text-anchor="middle" style="font-size:22px">mV</text>
  <path id="fast" d="{FAST}" fill="none" stroke="#7DD3FC" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  <path id="nodal" d="{NODAL}" fill="none" stroke="#FFD166" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  <path id="up" d="M566 340 C586 320 600 222 616 206" fill="none" stroke="#F87171" stroke-width="10" stroke-linecap="round"/>
  <path id="dr" d="M490 400 L566 340" fill="none" stroke="#4ADE80" stroke-width="10" stroke-linecap="round"/>
  <g id="t-f"><text class="sky" x="262" y="572" text-anchor="middle">Ventricle, Purkinje</text><text class="s" x="262" y="606" text-anchor="middle">fast response</text></g>
  <g id="t-n"><text class="hl" x="670" y="572" text-anchor="middle">SA and AV nodes</text><text class="s" x="670" y="606" text-anchor="middle">slow response</text></g>
  <g id="l-na"><text class="sky" x="178" y="150">Sodium: steep</text></g>
  <g id="l-dr"><text class="good" x="500" y="466" style="font-size:28px">drifts up: pacemaker</text></g>
  <g id="l-ca"><text class="bad" x="670" y="150" text-anchor="middle">L-type calcium: slow</text></g>
""")

save(216, "Conduction system", "44.1", [
 Q("The question. Which of these principles applies to the sinoatrial and atrioventricular nodes?",
   "Which of the following principles apply to the **SA node** and **AV node**?"),
 A("The correct answer is {reveal}D: depolarization of the nodes depends largely on L-type calcium currents. {state}The nodes fire with calcium, not sodium.",
   ["They are fast-response tissues with a baseline membrane potential of -90 mV", "The SA node is a discrete endocardial structure that is easily damaged",
    "In most individuals most of the blood supply to both nodes comes from the left circumflex",
    "Depolarization of the SA and AV nodes depends largely on L-type calcium currents",
    "Conduction velocity of the nodes is much faster than the infranodal conduction system"], 3,
   "The SA and AV nodes depolarise mainly through **L-type calcium currents**."),
 DIV,
 D("Two kinds of action potential",
   "{fast}A ventricular cell rests at minus 90 millivolts, and fires with a fast sodium current: a steep upstroke. {nodal}A nodal cell rests higher, near minus 60, {drift}and drifts upward by itself: that is the pacemaker. {ca}Its upstroke is slow, carried by L-type calcium channels. So the nodes conduct slowly.",
   svg,
   [drw("#fast", "fast", dur=1.8, note="Fast response: rest at −90 mV, a steep upstroke on sodium."), show("#t-f"), show("#l-na", at=0.9),
    to("#g90", stroke="#7DD3FC", dur=0.4), 
    drw("#nodal", "nodal", dur=2.4, note="Nodal cells rest higher, near −60 mV."), show("#t-n"), to("#g60", stroke="#FFD166", dur=0.4),
    drw("#dr", "drift", dur=0.7, note="Phase 4 drifts upward by itself: automaticity."), show("#l-dr", at=0.3),
    drw("#up", "ca", dur=0.8, note="A slow upstroke on L-type calcium channels: slow conduction."), show("#l-ca", at=0.3)]),
 WN("{a}So the nodes are slow-response tissue, resting near minus 60. {b}The sinus node lies under the epicardium, where the superior vena cava meets the atrium. {c}Both nodes are usually fed by the right coronary artery, {e}and they conduct far more slowly than the His-Purkinje system.",
   [W("a", 0, "Slow-response tissue, resting near −60 mV"), W("b", 1, "The SA node is subepicardial, at the SVC-atrial junction"),
    W("c", 2, "Usually the right coronary artery"), W("e", 4, "The nodes conduct far more slowly")]),
 R("Take home. {a}Sodium fires the working muscle; calcium fires the nodes. {answer}Nodal depolarization depends on L-type calcium currents.",
   [("a", "**Sodium** fires the working muscle; **calcium** fires the nodes")],
   "D · Nodal depolarization: **L-type calcium** currents"),
])
