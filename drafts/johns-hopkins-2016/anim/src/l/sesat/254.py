from sb import *
from atlas import *
from propk import *

GOLD = "#E6B94F"
fp = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
ARCH = "M440 196 C340 200 326 290 330 370 C336 490 390 566 500 566"
LA1, LA2 = "M618 370 C613.5 326.5 607 283 598 246", "M606 290 C604 275 601 260 598 246"
LB1, LB2 = "M626 494 C625 457 622.5 413.5 618 370", "M626 494 C626 480 625 466 624 452"
RINGP = ARCH + " C556 566 596 552 618 520 C628 430 618 320 598 246 C560 176 500 176 440 196"
lig = lambda i, d: f'<g id="{i}"><path d="{d}" fill="none" stroke="#7C6B41" stroke-width="20"/><path d="{d}" fill="none" stroke="#E6D7AE" stroke-width="13"/></g>'
SC = ('<g id="sc" opacity="0" transform="translate(150 -30)"><path d="M612 362 L752 404 M612 378 L752 336" stroke="#4E545B" stroke-width="9" stroke-linecap="round"/>'
      '<circle cx="772" cy="410" r="18" fill="none" stroke="#4E545B" stroke-width="8"/><circle cx="772" cy="330" r="18" fill="none" stroke="#4E545B" stroke-width="8"/><circle cx="684" cy="370" r="6" fill="#4E545B"/></g>')
def ring_(sq):
    tr, ox, oy = (54, 78, 36) if sq else (78, 100, 46)
    op = ' opacity="0"' if sq else ""
    o = tube("M612 534 C690 560 780 534 880 490", 30, "art", "lsa", cap="round") + tube(ARCH, 66, "art", "arch", cap="round")
    o += '<circle cx="416" cy="546" r="24" fill="#6E1D16" opacity=".4"/>'
    o += lig("lig-a", LA1) + lig("lig-b", LB1)
    o += tube("M500 566 C556 566 596 552 618 520", 64, "art", "div", cap="round") + tube("M580 200 L581 201", 92, "ven", "pa", cap="round")
    o += (f'<ellipse id="oes-e" cx="494" cy="474" rx="{ox}" ry="{oy}" fill="#E7A193" stroke="#A9574A" stroke-width="5"/>'
          f'<ellipse id="tr-e" cx="470" cy="330" rx="{tr}" ry="74" fill="#FDFCF8" stroke="#A39679" stroke-width="16"/>')
    o += f'<g id="t-tr"{op}>' + txt(470, 342, "trachea") + '</g>' + f'<g id="t-oe"{op}>' + txt(494, 486, "oesophagus") + '</g>'
    o += txt(480, 44, "front") + txt(480, 772, "back")
    o += lab("l-aa", 60, 110, ["ascending", "aorta"], (414, 186), frm=(236, 100)) + lab("l-pa", 700, 110, ["pulmonary", "artery"], (616, 186))
    o += lab("l-ar", 60, 380, ["right", "aortic arch"], (330, 372), frm=(274, 400)) + lab("l-da", 60, 690, ["descending", "aorta"], (410, 556), frm=(252, 668))
    o += lab("l-k", 600, 680, ["Kommerell", "diverticulum"], (590, 562), frm=(660, 648))
    o += '<g id="l-s">' + txt(770, 596, "left subclavian") + '</g>' + lab("l-l", 690, 350, ["ligamentum", "arteriosum"], (624, 384), frm=(684, 366))
    return o + SC + fp("f-ring", RINGP)
VB = "40 0 920 800"

save(254, "A vascular ring closed by the ligamentum", "254", [
 Q("The question. A six-month-old has noisy breathing. CT shows a right aortic arch, with the left subclavian artery arising from a Kommerell diverticulum. The best next step?",
   "Age 6 months, noisy breathing. CT: **right aortic arch**; the left subclavian artery arises from a **Kommerell diverticulum** on the descending aorta.", ask="The best next step?"),
 A("The answer is {reveal}B. {state}Divide the ligamentum arteriosum.",
   ["Aortopexy", "Division of the ligamentum arteriosum", "Suspension of the innominate artery", "Tracheopexy"], 1,
   "**Divide the ligamentum** arteriosum."),
 DIV,
 D("A ring round the airway",
   "{a}The arch passes to the right of the trachea, {k}and its diverticulum runs behind the oesophagus. {l}On the left, the ligamentum arteriosum ties it to the pulmonary artery. {r}The ring is complete, {s}and squeezes trachea and oesophagus.",
   SVG(VB, ring_(False)),
   [show("#l-ar", "a"), pulse("#arch", "a", times=2, note="The arch passes right of the trachea,"),
    show("#l-k", "k"), show("#l-s", "k", at=.5), show("#l-da", "k", at=.9), pulse("#div", "k", times=2, note="Its diverticulum lies behind the oesophagus."),
    show("#lig-a, #lig-b", "l"), show("#l-l", "l", at=.3), pulse("#lig-a, #lig-b", "l", times=2, at=.5, note="The ligamentum closes the ring on the left."),
    flow("#f-ring", "r", color=GOLD, r=9, count=6, dur=3.0, note="A complete ring."),
    to("#t-tr, #t-oe", "s", opacity=0, dur=.3), to("#tr-e", "s", attr={"rx": 54}, dur=1.2), to("#oes-e", "s", attr={"rx": 78, "ry": 36}, dur=1.2, note="It squeezes the trachea and oesophagus.")]),
 D("Open the ring",
   "{c}Through a left thoracotomy the surgeon divides the ligamentum. {o}The ring springs open and frees the airway. {k}A large diverticulum can still compress, so many also resect it and move the subclavian to the left carotid.",
   SVG(VB, ring_(True)),
   [hide("#l-l", "c"), to("#sc", "c", opacity=1, x=0, y=0, dur=.7, at=.2, note="Left thoracotomy: divide the ligamentum."),
    to("#lig-a path", "o", attr={"d": LA2}, dur=.5), to("#lig-b path", "o", attr={"d": LB2}, dur=.5), to("#sc", "o", opacity=0, x=150, y=-30, dur=.6, at=.2),
    to("#div, #lsa, #lig-b, #l-k, #l-s", "o", x=30, y=16, dur=1.2, at=.4),
    to("#tr-e", "o", attr={"rx": 78}, dur=1.2, at=.6), to("#oes-e", "o", attr={"rx": 100, "ry": 46}, dur=1.2, at=.6), to("#t-tr, #t-oe", "o", opacity=1, dur=.5, at=1.6, note="The ring springs open: the airway is free."),
    pulse("#div", "k", times=2, note="A large diverticulum can still compress:"), to("#div", "k", opacity=.35, dur=.8, at=2.2, note="resect it; subclavian to the left carotid.")]),
 WN("{a}Aortopexy and {b}innominate suspension treat innominate compression or a soft trachea. {d}Tracheopexy does not open a ring.",
    [W("a", 0, "For **innominate compression** or malacia."), W("b", 2, "For **innominate artery** compression."), W("d", 3, "Does **not open** a ring.")]),
 R("Take home. {a}Right arch, Kommerell diverticulum and left ligamentum: a ring. {b}Symptoms mean surgery. {answer}Divide the ligamentum arteriosum.",
   [("a", "Right arch + Kommerell + left ligamentum = a **ring**"), ("b", "Symptoms mean **surgery**")],
   "**Divide the ligamentum** arteriosum"),
])
