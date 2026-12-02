from sb import *

ticks = "".join(f'<path class="thin" d="M{100+140*i} 620 L{100+140*i} 636"/><text class="s" x="{100+140*i}" y="672" text-anchor="middle">{3.5+0.5*i:.1f}</text>' for i in range(6))
sizes = "".join(f'<text id="t{int(v*10)}" class="big" x="450" y="296" text-anchor="middle">{v:.1f} cm</text>' for v in (3.5, 4.0, 4.5, 5.0, 5.5))
def flag(fid, x, row, name, cls, act):
    y = 486 if row == 0 else 552
    return (f'<g id="{fid}"><path class="thin" d="M{x} 618 L{x} {y+40}"/><text class="{cls}" x="{x}" y="{y}" text-anchor="middle">{name}</text>'
            f'<text class="s" x="{x}" y="{y+30}" text-anchor="middle" style="font-size:24px">{act}</text></g>')

svg = SVG("40 66 820 650", f"""
  <circle id="ao" cx="450" cy="284" r="98" fill="#5E1418" stroke="#C98A8A" stroke-width="14"/>
  <text class="mono" x="450" y="104" text-anchor="middle">ASCENDING AORTA</text>
  {sizes}
  <path class="axis" d="M80 620 L820 620"/>
  {ticks}
  <text class="s" x="820" y="704" text-anchor="end" style="font-size:24px">diameter, cm</text>
  <path id="mark" d="M100 612 l-13 -22 l26 0 Z" fill="#FFD166"/>
  {flag("f40", 240, 0, "Loeys-Dietz", "bad", "operate")}
  {flag("f45", 380, 1, "Normal wall", "good", "watch")}
  {flag("f50", 520, 0, "Marfan", "bad", "operate")}
  {flag("f55", 660, 1, "All others", "bad", "operate")}
""")

def grow(cue, r, x, old, new, fl, note):
    return [to("#ao", cue, attr={"r": r}, dur=1.1, note=note), to("#mark", x=x, dur=1.1),
            hide(f"#t{old}", dur=0.2), show(f"#t{new}", at=0.5, dur=0.3), show(f"#{fl}", at=0.9, pop=True)]

save(194, "Ascending aortic aneurysm", "39.4", [
 Q("The question. Which of these is not an indication for surgery?",
   "Which is **not** an indication for **surgery** on the ascending aorta?"),
 A("The correct answer is {reveal}E: an ascending aorta of 4.5 centimetres, without a heritable connective tissue disorder. {state}At 4.5 centimetres, a normal aortic wall is watched, not operated.",
   ["Symptomatic aneurysm", "Ten percent increase in size over 1 year", "Ascending aorta diameter of 4 cm in LDS", "Progressive aortic insufficiency",
    "Ascending aorta diameter of 4.5 cm and nonheritable connective tissue disorder"], 4,
   "An ascending aorta of **4.5 cm** with no heritable disorder is watched, not operated."),
 DIV,
 D("The threshold depends on the wall",
   "The threshold depends on the wall. {lds}In Loeys-Dietz syndrome the aorta dissects early: operate at about 4 centimetres. {q}At 4.5, with a normal wall, we only watch. {mfs}In Marfan syndrome, operate at 5. {deg}And with no heritable disorder, at 5.5.",
   svg,
   grow("lds", 112, 140, 35, 40, "f40", "Loeys-Dietz: dissection at small diameters. Operate at about 4.0 to 4.2 cm.")
   + grow("q", 126, 280, 40, 45, "f45", "4.5 cm with a normal wall: imaging every 6 to 12 months.")
   + grow("mfs", 140, 420, 45, 50, "f50", "Marfan syndrome: operate at 5.0 cm.")
   + grow("deg", 154, 560, 50, 55, "f55", "No heritable disorder: operate at 5.5 cm.")
   + [to("#ao", stroke="#F87171", dur=0.5, at=1.0)],
   hidden=["#t40", "#t45", "#t50", "#t55"]),
 P("Size is not everything",
   "Size is not everything. Operate at any diameter for {a}symptoms, {b}rapid growth, half a centimetre a year or more, {c}or progressive aortic regurgitation.",
   [I("a", "Symptoms", "Pain from the aneurysm means impending rupture or dissection", "bad", "alert"),
    I("b", "Rapid growth", "0.5 cm or more in a year", "bad", "alert"),
    I("c", "Progressive aortic regurgitation", "The dilating root pulls the cusps apart", "bad", "alert")]),
 R("Take home. {a}4 in Loeys-Dietz, 5 in Marfan, 5.5 for the rest. {answer}4.5 centimetres with a normal wall is not an indication.",
   [("a", "**4.0** Loeys-Dietz · **5.0** Marfan · **5.5** everyone else")],
   "E · **4.5 cm** without a heritable disorder: watch"),
])
