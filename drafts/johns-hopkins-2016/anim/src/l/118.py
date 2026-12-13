from sb import *
from atlas import *

SHELL = "M110 210 L110 720 C110 762 132 772 160 772 L360 772 C388 772 410 762 410 720 L410 210"
BAGF = "M600 310 C600 256 880 256 880 310 L880 700 C880 764 600 764 600 700 Z"
BAGC = "M668 310 C668 256 812 256 812 310 L796 700 C796 764 684 764 684 700 Z"
Y0, YB = 430, 766
ticks = "".join(f'<path d="M410 {y} L436 {y}" stroke="#4E545B" stroke-width="4"/><text class="s" x="444" y="{y + 9}">{v}</text>' for y, v in ((700, "0.5 L"), (600, "1 L"), (500, "1.5 L"), (400, "2 L"), (300, "2.5 L")))
svg = SVG("0 60 1000 860", f"""
  {DEFS}<clipPath id="sc"><path d="{SHELL} Z"/></clipPath>
  <path d="{SHELL} Z" fill="#FBF9F4"/><g clip-path="url(#sc)"><rect id="lv" x="100" y="{Y0}" width="320" height="{YB - Y0 + 20}" fill="#D9584A"/><rect id="lvs" x="100" y="{Y0}" width="120" height="{YB - Y0 + 20}" fill="#F08A7B" opacity=".35"/></g>
  <path id="iface" d="M116 {Y0} L404 {Y0}" stroke="#E8472A" stroke-width="12" stroke-linecap="round"/>
  <path d="{SHELL}" fill="none" stroke="#767D86" stroke-width="12" stroke-linejoin="round" stroke-linecap="round"/>{ticks}
  {tube("M190 120 L190 250", 30, "ven")}{tube("M260 772 L260 850", 30, "ven")}
  <text class="mono" x="318" y="262" text-anchor="middle">AIR</text>
  <path id="fb" d="M190 720 C200 640 180 540 190 {Y0 + 8}" fill="none" stroke="none"/>
  {tube("M740 150 L740 270", 30, "ven")}{vol(BAGF, "art", "bag", lx=.3, ly=.2)}{tube("M740 752 L740 850", 30, "ven")}
  <text x="260" y="906" text-anchor="middle">open: hard shell</text><text x="740" y="906" text-anchor="middle">closed: soft bag</text>
  {lab("l-v", 480, 130, ["volume read", "off the scale"], cls="good s", lh=30)}
  {lab("l-b", 480, 130, ["venous air rises", "and escapes"], cls="good s", lh=30)}
  {lab("l-i", 30, 100, "air meets blood", (150, Y0), "bad", frm=(70, 112))}
  {lab("l-c", 786, 130, ["no air inside:", "minimal interface"], cls="good s", lh=30)}
""")
lvl = lambda y, **kw: [to("#lv, #lvs", attr={"y": y}, **kw), to("#iface", attr={"d": f"M116 {y} L404 {y}"}, **{k: v for k, v in kw.items() if k == "dur"})]

save(118, "Venous reservoirs", "24.3", [
 Q("The question. Which of the following is not an advantage of an open venous reservoir, compared to a closed venous reservoir?",
   "Which is **not** an advantage of an **open** venous reservoir over a closed one?"),
 A("The correct answer is {reveal}D. {state}An open reservoir does not minimize the air-blood interface: it increases it.",
   ["Facilitation of volume measurements", "Easier to manage venous air", "Larger capacity", "Minimizes air-blood interface", "Reduced cost"], 3,
   "An open reservoir **increases** the air-blood interface."),
 DIV,
 D("Hard shell or soft bag",
   "{o}An open reservoir is a rigid, vented container. The blood level moves against a scale, so the volume is easy to read. {b}Air coming down the venous line simply rises to the surface and escapes. It is also large, and cheap. {i}But the blood has a free surface. That air-blood interface activates it: complement, and inflammation. {c}A closed reservoir is a collapsible bag. It empties by collapsing, with no air inside.",
   svg,
   lvl(560, cue="o", dur=1.4, note="Open reservoir: the volume is read directly from the level.") + [show("#l-v", at=0.2)] + lvl(Y0, at=1.8, dur=1.4) +
   [hide("#l-v", "b", dur=0.2), show("#l-b"), flow("#fb", until="i", count=6, dur=1.8, color="#FBF9F4", r=9, note="Venous air rises to the surface and leaves through the vent. Large capacity, low cost."),
    hide("#l-b", "i", dur=0.2), show("#iface", note="A free surface: a large air-blood interface that activates the blood."), pulse("#iface", at=0.3, times=3, scale=1.03), show("#l-i", at=0.2),
    to("#bag path", "c", attr={"d": BAGC}, dur=1.6, note="Closed reservoir: a collapsible bag with no air, so the interface is minimal."), show("#l-c", at=0.3), to("#bag path", at=2.2, attr={"d": BAGF}, dur=1.6)],
   hidden=["#iface", "#l-v", "#l-b", "#l-i", "#l-c"]),
 CMP("Open against closed",
     "{a}So the open reservoir wins on measurement, on handling venous air, on capacity and on cost. {b}The closed bag wins on one thing: less contact between air and blood.",
     SIDE("a", "Open", "hl", ["Easy volume measurement", "Handles venous air", "Large and cheap"]),
     SIDE("b", "Closed", "good", ["Minimal air-blood interface", "Less blood activation"])),
 R("Take home. {a}Open reservoirs are practical, but their free surface exposes blood to air. {answer}Minimizing the air-blood interface is not their advantage.",
   [("a", "Free surface: **complement and inflammation**")],
   "D · **Minimizes air-blood interface**"),
])
