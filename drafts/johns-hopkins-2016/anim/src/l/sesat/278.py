from sb import *
from flow_atlas import *

question = Q(
    "Decades after an atrial septal defect was closed, a woman develops atrial flutter. The patch is intact, but both right chambers are enlarged. {ask}What was probably missed?",
    "**Right heart enlargement** persists after ASD closure.", "What could still be shunting?", ['Atrial flutter', 'Intact patch'])
answer = A(
    "The answer is {reveal}D. {state}Partial anomalous pulmonary venous return.",
    ['Scar from surgery', 'Intermittent atrial flutter', 'Childhood pulmonary hypertension', 'Partial anomalous pulmonary venous return'],
    3, "A **pulmonary vein** still drains into the right circulation.")

scene1 = ("The patch is intact",
          "{normal}A pulmonary vein normally carries oxygenated blood to the left atrium. {trace}Trace this one from the right lung. {wrong}It empties into the superior vena cava instead. {load}That extra blood fills the right atrium and then the right ventricle, without ever crossing the patch.")

scene2 = ("Read the reconstruction",
          "{vein}Find the two starred pulmonary veins in this reconstruction. {cava}Both enter the superior vena cava. {atrium}Follow it down to the right atrium. A scar could explain flutter, but it cannot supply this extra flow.")

recap = R("{key}When a sealed patch leaves a volume load, {answer}trace every pulmonary vein to its destination.",
          [("key", "A sealed septum can hide **another shunt**")], "D · **Anomalous pulmonary venous return**")

# The pulmonary vein is continuous with the upper cava. No flow crosses the patch.
def outer(big=False):
    return ("M453 321 C324 215 72 267 78 510 C79 650 210 779 502 856 "
            if big else "M453 321 C339 249 158 319 157 502 C168 649 305 753 502 856 ") + (
            "C679 773 810 637 791 460 C766 261 576 259 453 321 Z")


def right_atrium(big=False):
    return ("M439 355 C314 258 110 321 124 494 Q130 544 182 553 L434 553 Z"
            if big else "M439 355 C304 290 183 356 197 494 Q202 538 235 553 L434 553 Z")


def right_ventricle(big=False):
    return ("M151 565 Q236 740 458 788 Q430 683 433 567 Z"
            if big else "M227 565 Q278 697 458 788 Q430 683 433 567 Z")


normal = "M859 242 Q703 183 656 346 L636 396"
odd = "M66 269 Q122 182 285 227"
cava = "M285 80 Q277 250 316 392"
body = shadow(464,865,310)+lung(138,222,.61)+lung(756,222,.61,True)
body += tube(normal,54)+tube(cava,92,"ven")+cut(285,80,92,93,"ven")
body += area(outer(),paint("pink"),"#97424A",4,"outer")
body += area(right_atrium(),paint("bluepool"),BLUE,3,"ra")
body += area(right_ventricle(),paint("bluepool"),BLUE,3,"rv")
body += area("M471 352 C588 267 794 343 722 554 L479 554 Z",paint("redpool"),RED)
body += area("M492 570 L708 570 Q683 687 511 799 Q470 679 492 570 Z",paint("redpool"),RED)
body += group("patch",stroke("M455 349 L457 539",INK,25)+stroke("M455 349 L457 539","#FFE195",18)
              +stitches("",455,352,457,540,12,14))
for x,sign in ((234,1),(429,-1),(490,1),(711,-1)):
    d=f"M{x} 556 q{sign*43} 18 {sign*44} 79"
    body+=group("lateral" if x==234 else "",stroke(d,"#925839",20)+stroke(d,"#FFE8B9",14))
body+=disk(314,375,38,BLUE,ry=20)+disk(642,368,34,RED,ry=16)
body+=text(384,461,"RA",BLUE,38)+text(543,461,"LA",RED,38)
body+=text(386,677,"RV",BLUE,36)+text(537,677,"LV",RED,36)
body+=label("usual",565,106,"Normal return",(698,243),RED)
body+=label("svc",502,118,"Upper cava",(283,223),BLUE)
body+=label("sealed",188,824,"Sealed patch",(455,522),GOLD)
body+=label("source",121,62,"Right lung",(117,162),RED,36)
body+=group("vein",tube(odd,50))
body+=route("regular",normal+" Q623 530 589 631")
body+=route("extra",odd+" C293 375 251 431 289 520 Q319 594 313 688")
body+=route("top","M284 82 Q274 317 338 415")
s1=plate(scene1,body,[
    show("#usual","normal",note="Normal return enters the **left atrium**."),
    stream("regular","normal",RED,2.1,7,9),
    hide("#usual","trace"),show("#source",at=.23),drw("#vein path",dur=1.28),
    stream("extra","trace",RED,2.7,9,11,at=.85),
    show("#svc","wrong",note="A right lung vein feeds the **upper cava**."),
    stream("top","wrong",BLUE,1.5,4,8),
    shape("#outer",outer(True),"load",1.62,note="The extra volume loads both right chambers."),
    shape("#ra",right_atrium(True),dur=1.62),
    shape("#rv",right_ventricle(True),dur=1.62),to("#lateral",x=-65,dur=1.62),
    show("#sealed",at=1.7)
])
s2=F(*scene2, "lib:images/kirklin-5e/fig-29.4.jpg",
     "Kirklin/Barratt-Boyes Cardiac Surgery, Fig. 29.4",[
    M("ring","vein",x=.196,y=.124,r=.057,keep=False),
    M("ring","vein",x=.226,y=.267,r=.052,note="Two right pulmonary veins are marked with stars."),
    M("pointer","cava",x=.321,y=.32,note="Both connect to the **SVC**."),
    M("pointer","atrium",x=.495,y=.556,note="Extra blood reaches the right atrium (RA).")
])

finish(278, "The hidden shunt", [question, answer, DIV, s1, s2, recap])
