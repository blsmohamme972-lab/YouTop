from sb import *
from atlas import *

FAST = "M500 260 C380 320 360 520 500 640"
SLOW = "M500 260 C640 320 660 520 500 640"
svg = SVG("60 120 1200 760", f"""
  <rect x="300" y="160" width="400" height="90" rx="22" fill="#F3D3C4" stroke="#A9574A" stroke-width="4"/><text class="s" x="500" y="215" text-anchor="middle">atrium</text>
  <rect x="380" y="640" width="240" height="90" rx="22" fill="#E3D0B0" stroke="#7A5418" stroke-width="4"/><text class="s" x="500" y="695" text-anchor="middle">His bundle</text>
  <path id="fp" d="{FAST}" fill="none" stroke="#2D6CB0" stroke-width="12" stroke-linecap="round"/>
  <path id="sp" d="{SLOW}" fill="none" stroke="#C3952E" stroke-width="12" stroke-linecap="round" stroke-dasharray="4 14"/>
  <text class="s" x="300" y="460" text-anchor="end">fast</text><text class="s" x="700" y="460">slow</text>
  <path id="blk" d="M380 330 L440 390 M440 330 L380 390" stroke="#C0392B" stroke-width="12" stroke-linecap="round"/>
  <path id="down" d="{SLOW}" fill="none" stroke="none"/>
  <path id="up" d="M500 640 C360 520 380 320 500 260" fill="none" stroke="none"/>
  <path id="loop" d="M500 260 C640 320 660 520 500 640 C360 520 380 320 500 260" fill="none" stroke="none"/>
  {lab("l-p", 760, 220, ["fast pathway: long", "refractory period"], (390, 360), "")}
  {lab("l-b", 760, 340, ["an early beat is", "blocked going down", "the fast pathway"], (410, 360), "bad")}
  {lab("l-l", 760, 560, ["it goes down the slow", "one, comes back up the", "fast one, and circles"], (640, 460), "bad")}
""")

save(81, "AV node re-entry", "81", [
 Q("The question. AV node re-entry tachycardia is most likely with which electrophysiologic aberration?", "**AVNRT** starts with which block?"),
 A("The answer is {reveal}C. {state}Proximal antegrade block in the fast pathway.",
   ["Antegrade block, slow pathway", "Retrograde block, slow pathway", "Antegrade block, fast pathway", "Retrograde block, fast pathway"], 2,
   "**Antegrade block in the fast pathway**."),
 DIV,
 D("A circle in the node",
   "{p}The AV node has two pathways: a fast one, with a long refractory period, and a slow one, with a short one. {b}An early atrial beat finds the fast pathway still refractory, and is blocked going forward. {l}It travels down the slow pathway instead. By the time it reaches the bottom, the fast pathway has recovered, so the impulse returns up it, and circles again and again.",
   svg,
   [show("#l-p", "p", at=0.2, note="Dual AV nodal pathways."),
    show("#blk", "b", pop=True, note="Premature beat: antegrade block in the fast pathway."), show("#l-b", at=0.4),
    flow("#down", "l", count=3, dur=1.4, color="#C3952E", r=11), flow("#up", at=1.4, count=3, dur=1.0, color="#2D6CB0", r=11, note="Down the slow pathway, back up the fast one."),
    flow("#loop", at=2.6, count=4, dur=1.6, color="#C0392B", r=11, note="A re-entry circuit: AVNRT."), show("#l-l", at=1.2)],
   hidden=["#blk", "#l-p", "#l-b", "#l-l"]),
 WN("{a}A block in the slow pathway would leave the fast one to conduct normally. {d}A retrograde block in the fast pathway would stop the impulse coming back, so no circuit forms.",
    [W("a", "Block in the slow pathway", "Normal **fast** conduction."), W("d", "Retrograde fast block", "**No return**: no circuit.")]),
 R("Take home. {a}Blocked down the fast, down the slow, back up the fast. {answer}Antegrade block in the fast pathway.",
   [("a", "Early beat **blocked in the fast** pathway")],
   "C · **Antegrade fast block**"),
])
