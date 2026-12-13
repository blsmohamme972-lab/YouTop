from sb import *
from atlas import *

def arch(ox, gap, ident):
    g = {"C": (192, 222), "B": (262, 292), "A": (332, 362)}[gap]
    o = tube(f"M{ox + 140} 300 L{ox + g[0]} 300", 40, "art", cap="butt") + tube(f"M{ox + g[1]} 300 L{ox + 380} 300", 40, "art", cap="butt")
    o += tube(f"M{ox + 80} 760 L{ox + 80} 360 Q{ox + 80} 300 {ox + 142} 300", 46, "art") + tube(f"M{ox + 378} 300 Q{ox + 440} 300 {ox + 440} 360 L{ox + 440} 780", 40, "art")
    o += tube(f"M{ox + 170} 290 L{ox + 160} 160 M{ox + 240} 290 L{ox + 240} 160 M{ox + 310} 290 L{ox + 320} 160", 18, "art", cap="round")
    o += tube(f"M{ox + 250} 600 C{ox + 330} 560 {ox + 400} 500 {ox + 428} 470", 28, "mix")
    o += f'<text x="{ox + 260}" y="120" text-anchor="middle" style="font-size:56px;font-weight:700;fill:#25282D">{gap}</text>'
    return f'<g id="{ident}">{o}<circle cx="{ox + (g[0] + g[1]) / 2}" cy="300" r="40" fill="none" stroke="#C0392B" stroke-width="6"/></g>'
svg = SVG("20 60 1440 1000", DEFS + arch(0, "A", "pa") + arch(480, "B", "pb") + arch(960, "C", "pc") + f"""
  {lab("n-a", 150, 840, ["after the left", "subclavian"], cls="good", lh=30)}{lab("p-a", 150, 920, ["about 1 in 3"], cls="s")}
  {lab("n-b", 630, 840, ["between carotid", "and subclavian"], cls="", lh=30)}{lab("p-b", 630, 920, ["about 2 in 3"], cls="s")}
  {lab("n-c", 1110, 840, ["before the left", "carotid"], cls="", lh=30)}{lab("p-c", 1110, 920, ["under 1%"], cls="s")}
  {lab("l-d", 40, 1010, ["The ductus (purple) feeds the descending aorta"], cls="hl")}
""")

save(40, "Interrupted aortic arch", "40", [
 Q("The question. Which statement about interrupted aortic arch is correct?",
   "Which statement about **interrupted aortic arch** is correct?"),
 A("The correct answer is {reveal}B. {state}In type A, the interruption is distal to the origin of the left subclavian artery.",
   ["IAA is classified into 4 types by the site of interruption", "In type A, the interruption is distal to the left subclavian artery",
    "In type B, it is proximal to the left common carotid artery", "In type C, it is distal to the left common carotid artery", "Type B accounts for about one third of cases"], 1,
   "Type **A**: beyond the **left subclavian**."),
 DIV,
 D("Where the arch breaks",
   "{a}There are three types, named by where the arch is interrupted. In type A, the break lies beyond the left subclavian artery. About one in three. {b}In type B, between the left carotid and the left subclavian. About two in three: the commonest. {c}In type C, between the innominate and the left carotid artery. Very rare. {d}In each, the ductus feeds the descending aorta, and a large V S D is usual.",
   svg,
   [show("#pa", "a", dur=0.6, note="Type A: distal to the left subclavian artery, about 30%."), show("#n-a", at=0.6), show("#p-a", at=1.4),
    show("#pb", "b", dur=0.6, note="Type B: between the left carotid and left subclavian, about 2/3."), show("#n-b", at=0.6), show("#p-b", at=1.4),
    show("#pc", "c", dur=0.6, note="Type C: between the innominate and left carotid, under 1%."), show("#n-c", at=0.6), show("#p-c", at=1.4),
    show("#l-d", "d", note="Ductal dependence; usually a nonrestrictive VSD.")],
   hidden=["#pa", "#pb", "#pc", "#n-a", "#p-a", "#n-b", "#p-b", "#n-c", "#p-c", "#l-d"]),
 WN("Why not the others? {a}There are three types, not four. {c}Type B lies beyond the left carotid. {d}Type C lies before it. {e}And type B is about two thirds.",
    [W("a", "A · four types", "**three**: A, B, C"), W("c", "C · B proximal to the carotid", "**distal** to it"), W("d", "D · C distal to the carotid", "**proximal** to it"), W("e", "E · B one third", "**two thirds**")]),
 R("Take home. {a}A, B, C run backwards along the arch: subclavian, carotid, innominate. {answer}In type A, the interruption is distal to the left subclavian artery.",
   [("a", "**B** is the commonest")],
   "B · **Type A: beyond the left subclavian**"),
])
