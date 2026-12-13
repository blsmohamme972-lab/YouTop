from sb import *
from atlas import *

def aorta(ox, i):
    return (f'<g id="{i}"><path id="{i}w" d="M{ox - 90} 300 L{ox - 90} 860 L{ox + 90} 860 L{ox + 90} 300 Z" fill="#F08A7B" stroke="#8C2B21" stroke-width="5"/>'
            f'<path id="{i}f" d="M{ox} 300 L{ox} 860 L{ox + 80} 860 L{ox + 80} 300 Z" fill="#F7DAD3"/>'
            f'<path d="M{ox - 80} 300 L{ox - 80} 860 L{ox - 6} 860 L{ox - 6} 300 Z" fill="#F7DAD3"/>'
            f'<path d="M{ox - 3} 300 L{ox - 3} 860" stroke="#8C2B21" stroke-width="6"/>'
            f'<rect x="{ox - 96}" y="160" width="192" height="150" rx="14" fill="#F4F1EA" stroke="#8F8A80" stroke-width="4"/>'
            f'<path d="M{ox - 90} 300 L{ox + 90} 300" {STITCH}/></g>')
svg = SVG("40 100 920 860", DEFS + aorta(280, "a1") + aorta(720, "a2") + f"""
  <path id="ff1" d="M320 320 L320 850" fill="none" stroke="none"/><path id="tf1" d="M240 320 L240 850" fill="none" stroke="none"/><path id="tf2" d="M680 320 L680 850" fill="none" stroke="none"/>
  <path id="clot" d="M720 300 L720 860 L800 860 L800 300 Z" fill="#7C3A30"/>
  <text class="s" x="280" y="140" text-anchor="middle">graft</text><text class="s" x="720" y="140" text-anchor="middle">graft</text>
  {lab("l-o", 60, 920, ["false lumen open:", "it grows, ruptures"], cls="bad", lh=34)}
  {lab("l-t", 560, 920, ["false lumen clotted:", "the good outcome"], cls="good", lh=34)}
""")

save(70, "Aortic dissection", "70", [
 Q("The question. Which is a negative prognostic predictor after repair of a thoracic aortic dissection?",
   "After repair, which is a **negative prognostic** sign?"),
 A("The correct answer is {reveal}B. {state}Persistence of the false lumen.",
   ["Elevated blood pressure", "Persistence of false lumen", "Thinning of aneurysmal wall", "Thrombosis of false lumen", "Early discharge"], 1,
   "A **patent false lumen** bodes ill."),
 DIV,
 D("Beyond the graft",
   "{r}After the proximal aorta is replaced with a graft, the dissection often continues beyond it. {o}If blood keeps flowing in the false lumen, the aorta dilates over the years, and may rupture or need another operation: about thirty percent in five years. It stays open in half or more of patients. {t}If the false lumen clots, that is the favourable outcome. Strict blood pressure control helps.",
   svg,
   [show("#a1, #a2", "r", dur=0.6, note="Residual distal dissection after proximal repair."), flow("#tf1", at=0.6, count=4, dur=1.6, color="#C0392B", r=8), flow("#tf2", at=0.6, count=4, dur=1.6, color="#C0392B", r=8),
    flow("#ff1", "o", count=5, dur=1.6, color="#C0392B", r=8, note="Patent false lumen: dilatation, rupture, reoperation (~30% at 5 years)."), to("#a1w", at=0.8, attr={"d": "M190 300 L190 860 L420 860 L420 300 Z"}, dur=2.0), to("#a1f", at=0.8, attr={"d": "M280 300 L280 860 L410 860 L410 300 Z"}, dur=2.0), show("#l-o", at=0.8),
    show("#clot", "t", dur=1.0, note="False lumen thrombosis: favourable. Anti-impulse therapy."), show("#l-t", at=0.6)],
   hidden=["#a1", "#a2", "#clot", "#l-o", "#l-t"]),
 WN("Why not the others? {a}High blood pressure is to be controlled, but the question asks for the predictor. {d}A clotted false lumen is the good sign. {e}And early discharge after a smooth repair is safe.",
    [W("a", "A · raised BP", "treated with **anti-impulse** therapy"), W("d", "D · thrombosed false lumen", "the **good** sign"), W("e", "E · early discharge", "**safe**")]),
 R("Take home. {a}Open false lumen, growing aorta. {answer}Persistence of the false lumen is a negative predictor.",
   [("a", "Patent false lumen: **follow it up**")],
   "B · **Persistent false lumen**"),
])
