from sb import *
from atlas import *

FS = "M282 100 L282 320 C290 420 330 480 350 520 C370 580 380 640 400 730"
FI = "M222 700 L222 520 C260 500 320 500 350 530 C370 580 380 640 400 730"
flows = f'<path id="fs" fill="none" stroke="none" d="{FS}"/><path id="fi" fill="none" stroke="none" d="{FI}"/>'
stiff = '<path id="stiff" d="M252 560 C250 640 300 760 426 866" fill="none" stroke="#E8472A" stroke-width="9" stroke-linecap="round" stroke-dasharray="2 18"/>'
svg1 = SVG("-110 40 1030 950", f"""
  {DEFS}{heart("repaired")}{stiff}{flows}
  <g id="l-s"><path class="lead" d="M258 640 L60 640"/><circle class="dot" cx="60" cy="640" r="5"/><text class="s" x="48" y="634" text-anchor="end">stiff right</text><text class="s" x="48" y="666" text-anchor="end">ventricle</text></g>
  <g id="l-v"><text class="good big" x="-96" y="850">Give volume</text><text class="s" x="-96" y="890">keep preload high</text></g>
  <g id="l-i"><text class="bad big" x="-96" y="850">Avoid inotropes</text><text class="s" x="-96" y="890">faster, stiffer filling</text></g>
""")
def ch(x1, y1, x2, y2):
    import math
    a = math.atan2(y2 - y1, x2 - x1); c, s = math.cos(a), math.sin(a); bx, by = x2 - 34 * c, y2 - 34 * s
    return (f'<g class="press"><path d="M{x1} {y1} L{bx:.0f} {by:.0f}" stroke="#E8472A" stroke-width="14" stroke-linecap="round" fill="none"/>'
            f'<path class="accent" d="M{x2} {y2} L{bx - 24 * s:.0f} {by + 24 * c:.0f} L{bx + 24 * s:.0f} {by - 24 * c:.0f} Z"/></g>')
svg2 = SVG("-110 40 1030 960", f"""
  {DEFS}{heart("repaired")}{stiff}{flows}
  <path id="fluid" d="M-110 850 C120 800 360 870 520 840 C700 806 820 850 920 824 L920 990 L-110 990 Z" fill="#E6C98A" stroke="#9A7420" stroke-width="3" opacity=".8"/>
  <g id="drain">{tube("M760 900 C820 860 860 760 900 640", 16, "neu", cap="round", dx=-3, dy=-3)}</g><path id="fd" fill="none" stroke="none" d="M760 900 C820 860 860 760 900 640"/>
  {ch(-70, 420, 120, 420)}{ch(910, 640, 790, 620)}{ch(880, 110, 800, 190)}{ch(40, 800, 200, 720)}
  <g id="l-p"><text class="bad big" x="-96" y="900">Positive pressure</text><text class="s" x="-96" y="940">less return, more load</text></g>
  <g id="l-b"><text class="good big" x="-96" y="120">Breathing</text><text class="good big" x="-96" y="168">alone</text><text class="s" x="-96" y="206">minimal airway</text><text class="s" x="-96" y="238">pressure</text></g>
  <g id="l-f"><text class="s" x="-96" y="700">effusion,</text><text class="s" x="-96" y="732">ascites:</text><text class="s" x="-96" y="764">drain</text></g>
""")

save(324, "Tetralogy of Fallot", "68.4", [
 Q("The question. What are the treatment strategies for restrictive physiology of the right ventricle after tetralogy repair?",
   "Treatment strategies for **restrictive RV physiology** after tetralogy repair?"),
 A("The correct answer is {reveal}E: all of the above. {state}Fill the stiff ventricle, and take every pressure off it.",
   ["Spontaneous ventilation with minimal airway pressure", "Volume infusion to maintain high preload", "Adequate drainage from pleural and peritoneal spaces",
    "Avoid inotropes", "All of the above"], 4,
   "**All of the above**: volume, gentle breathing, drainage, no inotropes."),
 DIV,
 D("A stiff right ventricle",
   "{s}After the repair, the right ventricle can be stiff, and fill poorly. {v}It needs a high filling pressure, so volume is given. {i}Inotropes speed the heart and stiffen filling further: they are avoided.",
   svg1,
   [show("#stiff", "s", note="Restrictive physiology: the right ventricle fills poorly."), show("#l-s", at=0.3), flow("#fs", at=0.4, until="v", count=2, dur=3.0, color="#FBF9F4", r=8), flow("#fi", at=0.9, until="v", count=2, dur=3.0, color="#FBF9F4", r=8),
    show("#l-v", "v", note="High preload: volume infusion."), flow("#fs", at=0.2, until="i", count=6, dur=2.0, color="#FBF9F4", r=9), flow("#fi", at=0.4, until="i", count=6, dur=2.0, color="#FBF9F4", r=9),
    hide("#l-v", "i", dur=0.3), show("#l-i", at=0.3, note="Inotropes raise the rate and worsen filling.")],
   hidden=["#stiff", "#l-s", "#l-v", "#l-i"]),
 D("Take the pressure off",
   "{p}Positive airway pressure squeezes the chest. Less blood returns, and the right ventricle pushes against more. {b}So the child breathes alone, or airway pressure is kept minimal. {d}Fluid in the pleura or the abdomen presses the same way: it is drained.",
   svg2,
   [show(".press", "p", stagger=0.15, pop=True, note="Positive pressure: less venous return, more RV afterload."), show("#l-p", at=0.3), flow("#fs", at=0.6, until="b", count=2, dur=3.2, color="#FBF9F4", r=8),
    hide(".press", "b", dur=0.5), hide("#l-p", dur=0.3), show("#l-b", at=0.4, note="Spontaneous ventilation, minimal airway pressure."), flow("#fs", at=0.6, until="d", count=5, dur=2.0, color="#FBF9F4", r=9), flow("#fi", at=0.8, until="d", count=5, dur=2.0, color="#FBF9F4", r=9),
    show("#fluid", "d", note="Effusions and ascites are drained."), show("#l-f", at=0.3), show("#drain", at=1.2), flow("#fd", at=1.5, count=5, dur=1.2, color="#E6C98A", r=8), to("#fluid", at=1.8, y=160, opacity=0, dur=1.8)],
   hidden=[".press", "#l-p", "#l-b", "#fluid", "#drain", "#l-f"]),
 R("Take home. {a}Fill it, do not squeeze it, do not whip it. {answer}All of the above.",
   [("a", "**Volume**, gentle breathing, **drainage**, no inotropes")],
   "E · **All of the above**"),
])
