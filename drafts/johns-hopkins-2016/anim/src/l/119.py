from sb import *
from atlas import *

BOWL = "M372 640 L398 392 C410 330 590 330 602 392 L628 640 Z"
bag = lambda i, x, y, w, h, fill: f'<g id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="26" fill="{fill}" stroke="#8F8A80" stroke-width="4"/><path d="M{x + w / 2 - 14} {y} L{x + w / 2 - 14} {y - 22} L{x + w / 2 + 14} {y - 22} L{x + w / 2 + 14} {y}" fill="#DDD8CF" stroke="#8F8A80" stroke-width="3"/></g>'
dots = lambda pts, f, s, r=9: "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="2.5"/>' for x, y in pts)
T1, T2, T3, T4 = "M196 262 C260 330 420 290 470 356", "M790 262 C730 320 590 296 532 356", "M612 540 C690 540 740 590 800 640", "M388 560 C320 580 262 640 226 684"
svg = SVG("0 60 1000 860", f"""
  {DEFS}{tube(T1, 16, "neu")}{tube(T2, 16, "neu")}{tube(T3, 16, "neu")}{tube(T4, 16, "neu")}
  {vol("M70 170 C70 290 310 290 310 170 Z", "art", "pool", lx=.3, ly=.1)}{dots(((130, 196), (190, 214), (250, 192)), "#F2D97E", "#A88C2E", 11)}{dots(((160, 230), (220, 236), (104, 186)), "#4E545B", "#25282D", 5)}
  <text class="mono" x="190" y="150" text-anchor="middle">SHED BLOOD</text>
  {bag("sal", 720, 130, 150, 130, "#DCE8F4")}<text class="mono" x="795" y="100" text-anchor="middle">SALINE</text>
  {vol(BOWL, "steel", "bowl", lx=.3, ly=.2)}<clipPath id="bc"><path d="M396 626 L416 400 C424 352 576 352 584 400 L604 626 Z"/></clipPath>
  <g clip-path="url(#bc)"><rect x="380" y="340" width="240" height="300" fill="#C98A7C"/><g id="super"><rect x="380" y="340" width="240" height="300" fill="#F6DC93"/></g>
    <g id="packed"><path d="M396 626 L416 400 C418 380 430 366 446 360 L440 626 Z" fill="#B03D31"/><path d="M604 626 L584 400 C582 380 570 366 554 360 L560 626 Z" fill="#B03D31"/></g></g>
  <g id="spin"><path d="M446 690 C470 712 530 712 554 690" fill="none" stroke="#25282D" stroke-width="6" stroke-linecap="round"/><path d="M540 676 L556 690 L538 704" fill="none" stroke="#25282D" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></g>
  {bag("waste", 780, 630, 170, 150, "#FBF9F4")}<g id="wfill"><rect x="786" y="690" width="158" height="84" rx="20" fill="#F6DC93"/>{dots(((820, 730), (870, 746), (910, 722)), "#F2D97E", "#A88C2E", 9)}{dots(((846, 712), (890, 760)), "#4E545B", "#25282D", 5)}</g>
  <text class="s" x="865" y="816" text-anchor="middle">waste: plasma, platelets,</text><text class="s" x="865" y="846" text-anchor="middle">fat, debris</text>
  {bag("ret", 90, 690, 170, 150, "#FBF9F4")}<g id="rfill"><rect x="96" y="730" width="158" height="104" rx="20" fill="#F7DAD3"/>{dots(((130, 770), (176, 800), (220, 770), (150, 812), (206, 812)), "#D9584A", "#8C2B21", 10)}</g>
  <text class="s" x="175" y="880" text-anchor="middle">returned: red cells in saline</text>
  <path id="f1" d="{T1}" fill="none" stroke="none"/><path id="f2" d="{T2}" fill="none" stroke="none"/><path id="f3" d="{T3}" fill="none" stroke="none"/><path id="f4" d="{T4}" fill="none" stroke="none"/>
  {lab("l-c", 660, 440, ["centrifuge:", "red cells", "to the wall"], cls="hl s", lh=30)}
""")

save(119, "Cell saving", "24.4", [
 Q("The question. Which is not an advantage of centrifugal cell saving, compared to cardiotomy suction?",
   "Which is **not** an advantage of centrifugal **cell saving** over cardiotomy suction?"),
 A("The correct answer is {reveal}E. {state}Cell saving does not reduce hemodilution.",
   ["Removal of microparticles", "Reduced inflammatory response", "Lower incidence of neuropsychologic deficits", "Improved field clearance and visualization", "Reduced hemodilution"], 4,
   "Cell saving does **not** reduce **hemodilution**."),
 DIV,
 D("Spin, wash, return",
   "{s}Blood shed into the field carries fat, debris and activated plasma. {c}A cell saver spins it. The heavy red cells pack against the wall of the bowl. {w}Saline washes them, and the plasma, platelets, fat and microparticles go to waste. {r}What returns is clean red cells, but suspended in saline. The plasma is gone, so the blood is no less diluted.",
   svg,
   [flow("#f1", "s", until="w", count=4, dur=1.8, color="#D9584A", r=8, note="Shed blood: red cells with fat, debris and activated plasma."), flow("#f1", at=0.4, until="w", count=2, dur=1.8, color="#F2D97E", r=7), show("#super", at=1.2, dur=1.2),
    show("#packed", "c", dur=1.2, note="Centrifugation: red cells are packed against the wall of the bowl."), show("#spin", pop=True), show("#l-c", at=0.3), pulse("#spin", at=0.6, times=4),
    flow("#f2", "w", until="r", count=4, dur=1.6, color="#9FC3E6", r=8, note="Saline wash: plasma, platelets, fat and microparticles are discarded."), flow("#f3", at=0.5, until="r", count=4, dur=1.6, color="#E6B94F", r=8), show("#wfill", at=1.0, dur=1.0), hide("#super", at=1.0, dur=1.4), hide("#l-c", dur=0.3),
    flow("#f4", "r", count=5, dur=1.8, color="#D9584A", r=8, note="Returned: washed red cells in saline. Hemodilution is not reduced."), show("#rfill", at=0.8, dur=1.0)],
   hidden=["#super", "#packed", "#spin", "#wfill", "#rfill", "#l-c"]),
 CMP("Washed or returned as it is",
     "{a}So against cardiotomy suction, which returns everything, the cell saver removes microparticles, lowers inflammation and neuropsychological deficits, and clears the field. {b}Its price: clotting factors and platelets are lost, and the saline dilutes just the same.",
     SIDE("a", "Cell saver gains", "good", ["Removes fat and microparticles", "Less inflammation", "Fewer neuropsychologic deficits"]),
     SIDE("b", "Its price", "bad", ["Plasma and platelets lost", "Red cells return in saline"])),
 R("Take home. {a}A cell saver returns washed red cells in saline. {answer}Reduced hemodilution is not one of its advantages.",
   [("a", "Washed red cells, **in saline**")],
   "E · **Reduced hemodilution**"),
])
