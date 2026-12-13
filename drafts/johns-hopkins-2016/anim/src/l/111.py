from sb import *
from atlas import *

LAD = "M648 492 C672 582 676 722 628 872"
GR = "M470 330 C570 372 726 480 700 640 C694 676 684 700 672 716"
terr = '<clipPath id="tc"><path d="' + VENT_X + '"/></clipPath><g clip-path="url(#tc)"><path id="terr" d="M600 596 C680 610 760 560 800 520 L820 900 L540 900 C580 800 596 700 600 596 Z" fill="#6C7186"/></g>'
svg = SVG("-130 30 1090 900", ext() + terr + f"""
  <path id="fl" d="{LAD}" fill="none" stroke="none"/><path id="fg" d="{GR} C660 770 650 830 628 872" fill="none" stroke="none"/>
  <g id="pl"><ellipse cx="664" cy="566" rx="11" ry="15" fill="#F2D97E" stroke="#7A6520" stroke-width="3.5"/></g>
  <g id="gr">{tube(GR, 15, "art", cap="round")}</g>
  {gauge("gs", -112, 520, 96, 300, "#D9584A", "supply")}{gauge("gf", 4, 520, 96, 300, "#C97868", "force")}
  {lab("l-s", 800, 130, ["coronary", "stenosis"], (676, 562), "bad", frm=(840, 180))}
  {lab("l-h", -112, 130, ["Hibernating:", "alive, but", "contracting less"], cls="hl")}
  {lab("l-g", 800, 130, ["bypass", "graft"], (716, 520), "good", frm=(840, 180))}
  {lab("l-r", -112, 130, ["Blood returns:", "contraction", "recovers"], cls="good")}
""")

save(111, "Hibernating myocardium", "23.1", [
 Q("The question. Which of the following is correct regarding hibernating myocardium?",
   "Which is correct regarding **hibernating myocardium**?"),
 A("The correct answer is {reveal}B. {state}Hibernating myocardium decreases its force of contraction as a response to an inadequate energy supply.",
   ["Does not contract despite adequate energy supply", "Decreases force of contraction as a response to inadequate energy supply", "Continues to contract poorly after return of adequate energy supply",
    "Actively stores energy because immediate demands are low", "Has discontinued all metabolic activity: complete absence of energy supply"], 1,
   "It **contracts less** because its **energy supply** is inadequate."),
 DIV,
 D("Supply down, work down",
   "{n}Heart muscle normally receives all the blood it needs, and contracts with full force. {s}A tight coronary stenosis cuts that supply, for weeks or months. {h}The muscle answers by turning its contraction down to match: it hibernates. It is short of energy, but alive. {g}Bring the blood back, with a bypass graft, {r}and the sleeping muscle wakes: its contraction recovers.",
   svg,
   [flow("#fl", "n", until="s", count=7, dur=2.0, color="#E8472A", r=7, note="Normal: supply meets demand, and the muscle contracts fully."),
    show("#pl", "s", pop=True, note="A tight stenosis: the blood supply falls, chronically."), show("#l-s", at=0.2), to("#gsf", at=0.4, attr=gset(520, 300, 0.4), dur=1.2), flow("#fl", at=0.3, until="g", count=2, dur=3.4, color="#E8472A", r=6),
    show("#terr", "h", opacity=0.42, dur=0.9, note="Hibernation: contraction is turned down to match the supply. The muscle stays alive."), to("#gff", at=0.3, attr=gset(520, 300, 0.4), dur=1.2), hide("#l-s", dur=0.2), show("#l-h", at=0.4),
    drw("#gr path", "g", dur=1.4, note="Revascularization restores the supply."), hide("#l-h", dur=0.2), show("#l-g", at=0.6),
    hide("#terr", "r", dur=1.2, note="Hibernating myocardium is viable: its function recovers after revascularization."), flow("#fg", count=7, dur=2.2, color="#E8472A", r=7), to("#gsf", attr=gset(520, 300, 1), dur=1.2), to("#gff", at=0.5, attr=gset(520, 300, 1), dur=1.4), hide("#l-g", dur=0.2), show("#l-r", at=0.4)],
   hidden=["#pl", "#terr", "#l-s", "#l-h", "#l-g", "#l-r"]),
 TB("Three kinds of quiet muscle",
    "{a}Hibernating muscle has a low supply, and recovers once flow returns. {b}Stunned muscle has its supply back already, yet contracts poorly for days. {c}Infarcted muscle has no metabolism left: it never recovers.",
    ["State", "Supply", "Recovers"],
    [ROW(["**Hibernating**", "low", "{+once flow returns+}"], "a", hi=True),
     ROW(["Stunned", "restored", "by itself, in days"], "b"),
     ROW(["Infarcted", "absent", "{-never-}"], "c")]),
 R("Take home. {a}Hibernation is a matched fall in supply and in work, in muscle that is still alive. {answer}It decreases its force of contraction in response to an inadequate energy supply.",
   [("a", "**Viable**: recovers after revascularization")],
   "B · **Less contraction** for an **inadequate energy supply**"),
])
