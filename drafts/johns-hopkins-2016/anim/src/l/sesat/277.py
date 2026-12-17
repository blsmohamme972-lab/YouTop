from sb import *
from flow_atlas import *

question = Q(
    "A toddler tires during feeds. The left atrium is enlarged and the mean mitral inflow gradient is fourteen millimeters of mercury. {ask}If a fibrous ring obstructs inflow, what should be done?",
    "A toddler has **obstructed mitral inflow** and a large left atrium.", "How should the ring be treated?", ['18 months', 'Mean gradient 14 mmHg'])
answer = A(
    "The answer is {reveal}C. {state}Resect the supravalvular mitral ring and preserve the native valve.",
    ['Beta blocker and repeat echo', 'Mitral valve replacement', 'Surgical ring resection', 'Balloon mitral valvuloplasty'],
    2, "**Remove the ring** above the mitral leaflets.")

scene1 = ("Locate the obstruction",
          "{atrium}Find the left atrium on this echo. {shelf}The white arrow points to a thin shelf. {valve}Notice where it sits in relation to the mitral valve.")

scene2 = ("Open valve, narrow inlet",
          "{open}In diastole the leaflets open. {ring}But blood meets a second opening just above them. {jet}The narrow ring funnels blood into a fast jet. {pressure}Pressure builds upstream in the left atrium.")

scene3 = ("Keep the moving parts",
          "{lift}Lift the fibrous shelf away from the valve. {free}The inlet is wider now. {fill}Blood can pass between the same two leaflets, with less resistance.")

recap = R("{key}Identify the level of obstruction. {answer}When the shelf is the problem, remove the shelf.",
          [("key", "**Above** the valve, on the atrial side")], "C · **Resect the supramitral ring**")

# The echo and both cutaways have the same orientation.
s1=F(*scene1,"lib:images/pediatric-cardiology-2024/fig-5-p1833.jpg",
     "Pediatric Cardiology (2024), Fig. 5, p. 1833",[
    M("pointer","atrium",x=.249,y=.15,note="LA · Left atrium"),
    M("ring","shelf",x=.329,y=.246,r=.038,note="A thin shelf on the **atrial side**"),
    M("pointer","valve",x=.325,y=.293,note="MV · Mitral valve below the shelf")
],crop={"x":.012,"y":.014,"w":.479,"h":.497})

L_CLOSED="M273 422 C348 393 418 474 451 468 Q413 485 368 454 Q331 425 273 440 Z"
L_OPEN="M273 422 C331 439 323 568 363 606 Q319 580 309 521 Q298 455 273 440 Z"
R_CLOSED="M632 422 C569 414 516 476 451 468 Q521 503 563 457 Q585 441 630 440 Z"
R_OPEN="M632 422 C598 421 556 533 534 577 Q566 563 591 508 Q613 451 630 440 Z"
L_CHORD="M319 748 L451 468 M374 790 L390 461"
R_CHORD="M592 718 L451 468 M535 765 L542 473"
LO="M319 748 L363 606 M374 790 L330 558"
RO="M592 718 L534 577 M535 765 L570 540"


def mitral(opened):
    heart_wall=("M254 428 C100 310 148 92 387 76 C702 33 838 297 643 432 "
                "C827 571 645 831 492 871 C241 880 105 622 254 428 Z")
    cavity=("M284 432 C126 288 230 113 404 113 C671 99 742 291 618 432 "
            "Q724 624 511 810 C298 824 194 635 284 432 Z")
    a=shadow(449,868,275)+area(heart_wall,paint("pink"),"#833940",5)
    a+=area(cavity,paint("redpool"),"#A34541",4)+gloss("M244 175 Q340 57 538 107",14,.58)
    a+=text(449,196,"LA",RED,48)+text(455,738,"LV",RED,48)
    for name,d in [("lc",LO if opened else L_CHORD),("rc",RO if opened else R_CHORD)]:
        a+=stroke(d,"#93612E",8,name)+stroke(d,"#FFE8BB",4,name+"hi")
    a+=vol("M298 723 Q314 637 363 739 L425 821 Q340 815 298 723 Z","mus")
    a+=vol("M576 686 Q650 638 612 735 Q573 816 492 838 Z","mus")
    a+=area(L_OPEN if opened else L_CLOSED,paint("tissue"),"#835929",5,"leafl")
    a+=area(R_OPEN if opened else R_CLOSED,paint("tissue"),"#835929",5,"leafr")
    a+=group("ring",vol("M230 347 Q285 325 424 360 Q434 383 405 383 Q281 356 258 387 Z","gold")
             +vol("M674 347 Q606 325 474 360 Q463 383 498 383 Q622 356 646 387 Z","gold"))
    a+=label("shelf",145,186,"Ring",(355,357),GOLD)
    a+=label("leaflets",758,638,"Leaflets",(561,534),INK,38)
    a+=label("jet",772,303,"Fast jet",(450,457),BLUE,36)
    a+=label("resist",449,48,"Pressure rises",color=RED)
    a+=group("press",stroke("M342 238 L296 192 M296 218 V192 H322 "
                             "M556 238 L602 192 M576 192 H602 V218", RED, 8))
    for i,delta in enumerate([-1,0,1]):
        d=f"M{450+delta*111} 243 C{450+delta*62} 312 {450+delta*10} 314 {450+delta*14} 374 Q{450+delta*21} 514 {451+delta*46} 687"
        a+=route("narrow"+str(i), d)
        d=f"M{450+delta*116} 241 Q{450+delta*66} 400 {450+delta*67} 664"
        a+=route("free"+str(i), d)
    return a


s2=plate(scene2,mitral(False),[
    shape("#leafl",L_OPEN,"open",1.4,note="The native leaflets can open."),
    shape("#leafr",R_OPEN,dur=1.4),shape("#lc,#lchi",LO,dur=1.4),shape("#rc,#rchi",RO,dur=1.4),
    show("#leaflets",at=1.12),
    show("#shelf","ring",note="The ring leaves only a narrow inlet."),pulse("#ring",at=.46,times=2,scale=1.035),
    show("#jet","jet",note="The highest speed is at the tight opening."),
    *[stream("narrow"+str(i),"jet",BLUE if i==1 else WHITE,1.15+i*.095,6,8) for i in range(3)],
    hide("#jet","pressure"),show("#press,#resist",at=.2,note="Pressure builds **upstream** of the ring."),
    to("#press",y=-29,at=.4,dur=.6,repeat=2,yoyo=True)
])

s3=plate(scene3,mitral(True),[
    show("#shelf","lift",note="Excise the obstructing tissue."),
    to("#ring",y=-280,scale=.71,svgOrigin="450 364",at=.37,dur=1.76),
    hide("#shelf",at=.45),hide("#ring",at=1.88,dur=.57),
    show("#leaflets","free",note="The mitral leaflets stay in place."),
    *[stream("free"+str(i),"fill",WHITE,1.8+i*.07,6,11) for i in range(3)],
    to("#leaflets",opacity=.8,dur=.4,note="The same valve now has a **wider inlet**.")
],hidden=["#press,#resist,#jet"])

finish(277, "Supramitral ring", [question, answer, DIV, s1, s2, s3, recap])
