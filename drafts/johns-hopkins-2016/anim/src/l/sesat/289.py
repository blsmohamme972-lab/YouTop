from sb import *
from flow_atlas import *

question = Q(
    "A child has a superior sinus venosus defect. Two right pulmonary veins enter the superior vena cava high above the atrium. {ask}Which repair separates the two streams?",
    "Two pulmonary veins enter the **upper cava** high above the heart.", "Which repair fits this anatomy?", ['Sinus venosus defect'])
answer = A(
    "Choose {reveal}B, the Warden procedure. {state}Give each stream its own path to the heart.",
    ['Long intracaval baffle alone', 'Warden procedure', 'Device closure', 'Patch with pulmonary vein reimplantation'],
    1, "The **Warden procedure** separates systemic and pulmonary venous flow.")

scene1 = ("Why the height matters",
          "{body}Blue blood comes down from the upper body. {lung}Red blood joins it from the right lung. {long}A tunnel from these high entries all the way to the defect would take up space inside the cava. {narrow}That could restrict systemic venous return.")

scene2 = ("Separate the streams",
          "{divide}Divide the cava above both pulmonary veins. {join}Connect the upper end to the right atrial appendage. {baffle}Close the top of the lower segment and direct its flow through the defect into the left atrium. {test}Check both routes. Which one now carries oxygenated blood?")

recap = R("{key}The upper end returns body blood to the right. {answer}The lower segment takes lung blood to the left.",
          [("key", "High pulmonary venous entry → **two paths**")], "B · **Warden procedure**")

UP = "M398 65 C398 101 398 150 398 211"
FREE = "M398 65 C398 98 383 119 363 151"
JOIN = "M398 65 C398 192 221 144 208 518"
DOWN = "M398 208 L398 590"
P1 = "M112 272 Q251 227 402 311"
P2 = "M109 363 Q277 319 406 412"
BAFFLE = "M324 508 C306 612 402 675 519 646"
BODY = UP+" L398 511 Q397 628 266 705"
MIX = " Q411 580 296 695"
NEW = " Q391 536 454 575 Q507 610 676 616"


def view():
    out = shadow(y=859)+lung(128,310,.67)
    d="M494 544 Q660 431 789 561 C963 777 655 903 484 779 C309 901 38 776 122 583 Q137 548 166 506 C163 435 237 420 251 487 Q391 449 494 544 Z"
    out += area(d,paint("pink"),"#9E3A43",5)
    out += gloss("M144 577 Q181 451 230 489 M544 532 Q702 463 777 572",10,.62)
    out += area("M482 569 C391 498 278 497 231 531 Q192 476 168 600 C100 755 349 833 478 752 Z",paint("bluepool"),BLUE)
    out += area("M517 571 C620 480 814 533 790 682 C775 783 621 813 518 753 Z",paint("redpool"),RED)
    out += area("M471 557 Q496 565 534 553 L542 652 L459 652 Z",paint("mixed"))
    out += stroke("M500 761 L500 646","#983C3D",37)+stroke("M500 753 L500 646","#F5AA96",26)
    out += text(352,744,"RA",BLUE,45)+text(675,734,"LA",RED,45)
    out += tube(DOWN,133,"ven","low") + tube(P1,52)+tube(P2,52) + tube(UP,133,"ven","up")
    out += cut(398,65,133,90,"ven")+group("ends",cut(398,219,133,90,"ven"))
    out += label("head",647,88,"Upper body",(427,112),BLUE)
    out += label("veins",644,269,"Lung veins",(313,277),RED)
    out += label("hole",678,415,"Defect",(498,597),PURPLE)
    out += label("tight",673,175,"Tight channel",(445,370),GOLD)
    out += label("top",189,889,"To right atrium",(208,503),BLUE,35)
    out += label("lower",692,335,"To left atrium",(428,522),RED)
    return out


a = view() + route("body",BODY)+route("high",P1+MIX)+route("lowflow",P2+MIX)
a += group("tunnel",stroke("M375 289 L375 521 Q375 633 522 599","#B03946",85)
           +stroke("M375 289 L375 521 Q375 633 522 599","#FFD0A3",73))
a += route("thin","M389 64 Q445 223 441 342 L441 529 Q476 632 293 710")
a += route("pflow","M123 280 Q371 225 375 324 L375 521 Q375 633 650 599")
s1=plate(scene1,a,[
    show("#head,#hole","body",note="The superior vena cava (SVC) drains into the RA."),
    stream("body","body",WHITE,1.75,7,10,until="long"),
    show("#veins","lung",note="Two lung veins enter high in the SVC."),
    stream("high","lung",RED,1.65,6,12,until="long"),
    stream("lowflow","lung",RED,1.56,5,10,until="long"),
    hide("#head,#veins","long"),drw("#tunnel path",dur=1.6,note="A long baffle would share this space."),
    stream("thin","long",WHITE,1.95,7,7,at=1.45),
    stream("pflow","long",RED,1.78,7,10,at=1.5),
    show("#tight","narrow",note="Less room for blood from the upper body.")
],hidden=["#top,#lower,#ends"])

b = view()+stroke("M313 211 H484",GOLD,8,"cutline",'stroke-dasharray="13 11"')
b += label("divide",659,144,"Above the veins",(428,213),GOLD)
b += stitches("join",145,499,271,509)+stitches("cap",333,225,464,225)
b += group("lining",tube("M398 245 L398 506 Q386 600 529 600",109,"art"))
b += group("baffle",stroke(BAFFLE,"#77472B",31)+stroke(BAFFLE,"#FFDD80",23)+
           stroke(BAFFLE,"#9A5932",6,extra='stroke-dasharray="2 16"'))
b += route("newbody",JOIN+" Q166 650 275 704")
b += route("newhigh",P1+NEW)+route("newlow",P2+NEW)
s2=plate(scene2,b,[
    show("#divide,#cutline","divide",note="Divide above the highest pulmonary vein."),
    shape("#up path",FREE,at=.72,dur=.83),show("#ends",at=1),
    hide("#divide,#cutline","join"),shape("#up path",JOIN,dur=1.47),
    show("#join path",at=1.31,stagger=.055),show("#join ellipse",at=1.47,stagger=.055),
    show("#top",at=1.6,note="Upper SVC → right atrial appendage"),
    hide("#ends","baffle"),show("#cap",at=.19),
    drw("#baffle path",at=.95,dur=1.46),show("#lining",at=1.3,dur=1.4),
    show("#lower",at=2.33,note="Lower SVC → defect → left atrium"),
    stream("newbody","test",WHITE,1.76,8,11,note="The **red channel** takes lung blood to the left."),
    stream("newhigh","test","#FFE693",1.89,7,11),stream("newlow","test","#FFE693",1.68,6,9)
],hidden=["#head,#veins,#hole,#tight"])

finish(289, "Warden repair", [question, answer, DIV, s1, s2, recap])
