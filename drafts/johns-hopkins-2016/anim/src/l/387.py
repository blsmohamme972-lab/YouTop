from sb import *
from atlas import *

AR = PAL["art"]
wl = lambda cx, a: (f"M{cx - a - 46} 880 L{cx - a - 46} 664 C{cx - a - 46} 640 {cx - a - 20} 630 {cx - a + 8} 640 L{cx - a + 8} 880 Z "
                    f"M{cx + a + 46} 880 L{cx + a + 46} 664 C{cx + a + 46} 640 {cx + a + 20} 630 {cx + a - 8} 640 L{cx + a - 8} 880 Z")
lum = lambda cx, a: f"M{cx - a + 6} 630 L{cx + a - 6} 630 L{cx + a - 6} 880 L{cx - a + 6} 880 Z"
def gr(cx, i, skirt=False, a=78):
    L, R = cusp_d(cx, 640, a, "closed")
    o = vol(wl(cx, a), "mus", i + "w") + f'<path id="{i}u" d="{lum(cx, a)}" fill="{RED}"/>'
    if skirt: o += tube(f"M{cx - a - 24} 560 C{cx - a - 16} 610 {cx - a - 22} 660 {cx - a - 22} 716 M{cx + a + 24} 560 C{cx + a + 16} 610 {cx + a + 22} 660 {cx + a + 22} 716", 13, "graft", i + "k", cap="round")
    o += wall3(root_d(cx, 640, a, 128, 84, 120), "graft", RED, i) + f'<rect x="{cx - 124}" y="98" width="248" height="24" fill="#F3F0EA"/>'
    o += f'<path id="{i}v" d="M{cx - a + 14} 641 L{cx + a - 14} 641" stroke="{RED}" stroke-width="32"/>' + leaf(i + "L", L) + leaf(i + "R", R)
    o += "".join(f'<ellipse id="{i}n{s}" cx="{cx + k * a}" cy="642" rx="14" ry="21" fill="{AR[1]}" stroke="{AR[3]}" stroke-width="3.5"/>' for s, k in (("l", -1), ("r", 1)))
    return o
A1 = 108
Lk, Rk = cusp_d(330, 640, A1, "leak")
two = SVG("60 60 1160 900", f"""
  {DEFS}{gr(330, "ra")}{gr(880, "rb", skirt=True)}
  <path id="jet" fill="none" stroke="none" d="M330 600 L330 880"/>
  <text x="330" y="936" text-anchor="middle">remodelling</text><text x="880" y="936" text-anchor="middle">reimplantation</text>
  <g id="l-u"><path class="lead" d="M240 650 L150 560"/><circle class="dot" cx="150" cy="560" r="5"/><text class="s" x="76" y="480">annulus</text><text class="s" x="76" y="512">left</text><text class="s" x="76" y="544">free</text></g>
  <g id="l-d"><text class="bad big" x="330" y="92" text-anchor="middle">Dilates, leaks again</text></g>
  <g id="l-k"><path class="lead" d="M986 690 L1060 620"/><circle class="dot" cx="1060" cy="620" r="5"/><text class="s" x="1040" y="540">annulus</text><text class="s" x="1040" y="572">held inside</text><text class="s" x="1040" y="604">the graft</text></g>
  <g id="l-s"><text class="good big" x="880" y="92" text-anchor="middle">Stays competent</text></g>
""")

save(387, "Connective tissue disorders", "82.5", [
 Q("The question. Which of the following is true for outcomes after operation in patients with connective tissue disorders?",
   "Which is true for **outcomes after operation** in **connective tissue disorders**?"),
 A("The correct answer is {reveal}A. {state}Remodeling techniques should be considered obsolete for pediatric patients.",
   ["Remodeling techniques should be considered obsolete for pediatric patients", "Ten-year survival after root replacement in Marfan children is about 60 percent", "The main cause for late reintervention is aortic regurgitation",
    "Prophylactic root replacement eliminates late cardiovascular morbidity", "Surgical mortality in Ehlers-Danlos is similar to other connective tissue disorders"], 0,
   "**Remodelling** is obsolete in **children**."),
 DIV,
 D("Two ways to spare the valve",
   "{r}Remodelling replaces the sinuses, but leaves the annulus unsupported. {d}In these patients the annulus goes on dilating, and the valve leaks again. {k}Reimplantation, the David operation, fixes the annulus inside the graft, {s}so it cannot stretch.",
   two,
   [show("#l-u", "r", note="Remodelling: the sinuses are replaced, the annulus is unsupported."), pulse("#ranl, #ranr", at=0.3),
    to("#ra path", "d", attr={"d": root_d(330, 640, A1, 136, 84, 120)}, dur=2.0, note="The annulus dilates and aortic regurgitation recurs."), to("#raw path", attr={"d": wl(330, A1)}, dur=2.0), to("#rau", attr={"d": lum(330, A1)}, dur=2.0),
    to("#rav", attr={"d": f"M{330 - A1 + 14} 641 L{330 + A1 - 14} 641"}, dur=2.0), to("#ranl", x=-(A1 - 78), dur=2.0), to("#ranr", x=A1 - 78, dur=2.0),
    to("#raL path", attr={"d": Lk}, dur=2.0), to("#raR path", attr={"d": Rk}, dur=2.0), hide("#l-u", dur=0.3), flow("#jet", at=1.6, until="k", count=6, dur=1.2, color="#E8472A", r=9), show("#l-d", at=1.4),
    show("#l-k", "k", note="Reimplantation (David): the annulus is fixed inside the graft."), pulse("#rbk", at=0.3),
    show("#l-s", "s", note="The preferred valve-sparing operation in children and young adults.")],
   hidden=["#l-u", "#l-d", "#l-k", "#l-s"]),
 P("After the root is replaced",
   "{a}Replacing the root does not end the disease: the rest of the aorta stays at risk. {b}And patients with Ehlers Danlos syndrome carry a much higher surgical risk, because their tissues are fragile.",
   [I("a", "The **rest of the aorta** stays at risk", icon="alert"), I("b", "Ehlers-Danlos: **much higher** surgical risk", tone="bad")]),
 R("Take home. {a}An unsupported annulus dilates in these children. {answer}Remodelling techniques should be considered obsolete for pediatric patients.",
   [("a", "Reimplantation **fixes the annulus**")],
   "A · **Remodelling is obsolete in children**"),
])
