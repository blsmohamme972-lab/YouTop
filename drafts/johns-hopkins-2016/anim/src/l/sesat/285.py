from sb import *
from flow_atlas import *

question = Q(
    "A three kilogram newborn has a tight aortic coarctation. The proximal arch measures four millimeters, with a Z score of minus one point eight. {ask}Which repair fits this anatomy?",
    "A newborn has **tight coarctation** with mild proximal arch hypoplasia.", "Which repair fits this arch?", ['3 kg', 'Arch 4 mm', 'Z = −1.8'])
answer = A(
    "Choose {reveal}C. {state}Resect the narrowing through a left thoracotomy and make an extended end to end connection.",
    ['Balloon angioplasty', 'Ductal stent and delayed repair', 'Left thoracotomy and extended repair', 'Sternotomy and arch patch'],
    2, "**Extended end-to-end repair** widens the junction under the arch.")

scene1 = ("Look beyond the pinch",
          "{arch}Follow the aorta past the branches to the head and arms. {pinch}The tightest spot lies just beyond the left subclavian artery. {size}The proximal arch is only mildly small in this case. That distinction helps determine the approach.")

scene2 = ("Why extend the join?",
          "{cut}Remove the narrowed segment. {extend}Extend the opening along the underside of the arch. {join}Bring the descending aorta up to meet this longer edge. {sew}The broad, slanting seam creates a wider path into the descending aorta.")

recap = R("{key}Judge the entire arch. A much smaller arch can require a different approach. {answer}Here, extend the connection.",
          [("key", "Focal narrowing and **mild arch hypoplasia**")], "C · **Extended end-to-end repair**")

ARCH = "M145 741 C151 529 85 205 390 182 C591 159 673 224 680 385 "
WALL = " C250 323 295 538 300 741 Z"
UPPER = ARCH + "L560 385 C542 322 496 288 403 302" + WALL
OPEN = ARCH + "L420 300 C415 301 410 302 403 302" + WALL
THROAT = "M560 385 C594 425 615 443 590 477 Q557 501 546 531 L700 531 C664 483 627 471 652 426 Q671 407 680 385 Z"
LOWER = "M546 531 L700 531 C727 598 691 685 718 766 L548 766 C539 689 526 595 546 531 Z"
RAISED = "M420 300 L680 385 C702 514 680 660 718 766 L548 766 C526 571 571 398 420 300 Z"
LUSTER = "M583 549 Q560 615 590 738"
LONG = "M482 341 Q567 420 590 738"
FLOW = "M218 706 C200 501 169 253 403 241 C573 232 607 292 622 395 "
BEFORE = FLOW + "C636 466 599 506 618 607 L634 744"
AFTER = "M218 706 C208 504 169 255 398 241 C570 234 614 343 616 457 Q617 658 634 744"


def arch():
    a = shadow(448,788,360,38)
    a += tube("M303 251 Q289 155 257 72",81)+cut(257,72,81,69)
    a += tube("M283 155 Q229 108 133 132",60)+cut(133,132,60,-13)
    a += tube("M417 203 L416 56",56)+cut(416,56,56,90)
    a += tube("M566 246 Q633 149 752 127",67)+cut(752,127,67,-13)
    a += vol(UPPER,"art","arch",.32,.29)
    a += gloss("M179 695 C176 482 112 228 401 208 Q546 192 615 263",17,.47)
    a += cut(222,742,155,89)
    a += vol(LOWER,"art","desc",.32,.12)
    a += stroke(LUSTER,WHITE,13,"light",'opacity=".43"')+cut(633,766,169,90)
    a += group("narrow",vol(THROAT,"art")+gloss("M591 408 Q646 459 583 513",9,.45))
    return a


a = arch()+route("before",BEFORE)
a += label("left",740,54,"Left subclavian",(684,145),RED,36)
a += label("coarc",440,465,"Pinch",(623,452),GOLD,41)
a += group("ring",disk(623,452,67,"none",WHITE,11)+disk(623,452,67,"none",GOLD,6))
a += label("size",426,613,"4 mm|Z = −1.8",(367,235),SEA,38)
a += group("calipers",stroke("M340 193 H392 M366 193 L372 295 M347 295 H397",WHITE,13)+
           stroke("M340 193 H392 M366 193 L372 295 M347 295 H397",SEA,6))
a += text(224,854,"From heart",RED,39)+text(631,854,"To body",RED,39)
s1 = plate(scene1,a,[
    show("#left","arch",note="Follow the arch into the descending aorta."),
    stream("before","arch",WHITE,2.4,11,9,until="size"),
    show("#ring,#coarc","pinch",note="The coarctation is beyond the last branch."),
    to("#ring",scale=.79,svgOrigin="623 452",repeat=3,yoyo=True,dur=.6),
    hide("#ring,#coarc","size"),show("#calipers",at=.22),
    show("#size",at=.5,note="The proximal arch is only **mildly small** here.")
])

b = arch()
b += group("cuts",stroke("M539 385 H703 M520 531 H723",WHITE,12)+
           stroke("M539 385 H703 M520 531 H723",RED,6,extra='stroke-dasharray="14 10"'))
b += route("incision","M558 385 C542 322 496 288 421 300","#FFEB87",12)
b += label("under",410,510,"Extend",(480,308),GOLD,39)
b += stitches("sew",420,300,680,385,11,16)
b += label("edge",420,485,"Longer|seam",(510,330),SEA,38)
b += route("after",AFTER)
s2 = plate(scene2,b,[
    show("#cuts","cut",dur=.16,note="Resect the narrowed segment."),
    to("#narrow",x=183,y=-12,rotation=24,svgOrigin="623 447",at=.45,dur=.8),
    hide("#narrow,#cuts",at=1.08,dur=.43),
    drw("#incision","extend",dur=1,note="Open the **underside of the arch**."),
    show("#under",at=.58),
    hide("#incision,#under","join"),shape("#arch path",OPEN,at=.1,dur=1.35),
    shape("#desc path",RAISED,at=.14,dur=1.48,note="Bring the lower end up to the arch."),
    shape("#light",LONG,at=.14,dur=1.48),
    show("#sew path","sew",dur=.23,stagger=.085),show("#sew ellipse",at=.11,dur=.2,stagger=.085),
    show("#edge",at=1,note="A longer seam makes a **wider connection**."),
    stream("after","sew",WHITE,1.72,10,11,at=1.1)
])

finish(285, "Aortic coarctation", [question, answer, DIV, s1, s2, recap])
