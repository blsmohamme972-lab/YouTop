from sb import *
from flow_atlas import *

question = Q(
    "An infant has a left pulmonary artery sling and a long, narrow trachea with complete cartilage rings. {ask}What else is needed when the artery is moved?",
    "A pulmonary artery sling surrounds a **long tracheal stenosis**.", "What must accompany artery relocation?", ['Complete rings', 'Respiratory distress'])
answer = A(
    "The answer is {reveal}C, slide tracheoplasty. {state}Use the airway itself to widen the narrow segment.",
    ['Aortopexy', 'Segmental resection', 'Slide tracheoplasty', 'Tracheal stent'],
    2, "**Slide tracheoplasty** widens the long, fixed narrowing.")

scene1 = ("Two kinds of narrowing",
          "{sling}The left pulmonary artery passes behind the trachea. {move}Moving the artery forward relieves external pressure. {ring}But complete rings of cartilage still hold the airway too narrow from within.")

scene2 = ("How the slide works",
          "{mid}Divide the narrow stretch at its midpoint. {slit}Open the upper half along the back, and the lower half along the front. {slide}Slide the two halves together. {sew}Their edges now form one shorter, wider airway.")

scene3 = ("Through the scope",
          "{before}Look at the small opening before repair. {after}Compare the view after the slide. The same airway tissue now encloses much more space.")

recap = R("{key}Move the artery to relieve compression. {answer}Widen the fixed stenosis with a slide.",
          [("key", "The sling and the rings need **different repairs**")], "C · **Slide tracheoplasty**")

# Axial view, anterior at the top. The anomalous branch is between airway and oesophagus.
back = "M219 343 C290 423 227 651 447 659 C610 648 638 355 813 355"
front = "M545 223 C588 206 634 199 714 272 C759 313 774 338 813 355"
a = shadow(448,838,261)
a += disk(449,751,131,paint("pink"),"#863C48",5,ry=62)
a += disk(449,751,96,"#6E3139",ry=21)
a += text(448,878,"Posterior",INK,36)
a += tube("M559 115 Q594 228 442 241 Q243 244 180 383 L92 391",85,"ven",cap="round")
a += group("lpa",tube(back,77,"ven","branch"))
a += airway_section(450,460,148)
a += label("sling",181,820,"Sling",(354,635),BLUE)
a += label("move",195,138,"New route",(656,227),SEA)
a += label("ring",703,724,"Complete ring",(530,569),RED)
a += text(453,480,"Air",WHITE,45)+text(447,65,"Anterior",INK,36)
a += stroke("M222 317 L253 395",GOLD,10,"divide",'stroke-dasharray="8 9"')
a += route("forward",front)
s1=plate(scene1,a,[
    show("#sling","sling",note="The artery runs behind the airway."),
    show("#divide",at=1.8),hide("#divide,#sling","move"),
    shape("#branch path",front,dur=1.55),
    show("#move",at=1.45,note="The left pulmonary artery now passes in front."),
    stream("forward","move",WHITE,1.16,5,9,at=1.55),
    show("#ring","ring",note="The cartilage still forms a **fixed ring**."),
])

# Straightened view of the stenotic segment. Both oblique cut edges converge
# on exactly the same line. Move each ring with its own half of the airway.
def half(upper, state):
    wide=state=="slide"
    d=37 if state=="apart" else 0
    r=145 if wide else 74
    if wide:
        y0,y1 = (253,253) if upper else (567,359)
        z0,z1 = (567,359) if upper else (672,672)
    else:
        y0=y1=163-d if upper else 462+d
        z0=z1=462-d if upper else 761+d
    l,h=450-r,450+r
    shape_d=f"M{l} {y0} L{h} {y1} L{h} {z1} L{l} {z0} Z"
    rings=[]
    for i in range(8):
        t=(i+.5)/8
        a,b=round(y0*(1-t)+z0*t),round(y1*(1-t)+z1*t)
        rings.append(f"M{l+7} {a} Q450 {(a+b)/2+12} {h-7} {b}")
    return [shape_d]+rings


def segment(upper):
    p=half(upper,"start")
    return area(p[0],paint("cart"),"#7E6D60",5)+"".join(
        stroke(d,"#7E6D60",12)+stroke(d,"#FFFBE4",7) for d in p[1:])


def slide(stage, cue, delay, dur):
    result=[]
    for upper,part in ((True,"top"),(False,"base")):
        paths=half(upper,stage)
        for i,d in enumerate(paths):
            sel=f"#{part} path:nth-child(1)" if not i else (
                f"#{part} path:nth-child({i*2}),#{part} path:nth-child({i*2+1})")
            result.append(shape(sel,d,cue,dur,at=delay))
    return result


b=shadow(450,878,235)
b+=group("top",segment(True))+group("base",segment(False))
b+=group("upper",airway(450,57,450,163,285,3)+cut(450,57,285,90,"bone"))
b+=group("lower",airway(450,761,450,864,285,3)+cut(450,864,285,90,"bone"))
b+=stroke("M352 462 H548",RED,9,"cut")
b+=label("centre",169,363,"Midpoint",(373,461),RED)
b+=stroke("M450 421 L450 136",PURPLE,10,"back",'stroke-dasharray="15 13"')
b+=stroke("M450 500 L450 787",RED,9,"front")
b+=label("rear",167,244,"Back wall",(449,282),PURPLE)
b+=label("ant",725,621,"Front wall",(448,644),RED)
b+=label("broad",167,624,"Wide join",(364,523),SEA)
b+=stroke("M305 567 L595 359",SEA,7,"seam")
b+=stitches("sew",305,567,595,359,15,19)
for x, sign in [(222,1),(674,-1)]:
    y=307 if sign==1 else 610
    b+=stroke(f"M{x} {y} v{sign*148} m-24 {-sign*22} l24 {sign*22} 24 {-sign*22}",SEA,12,"arrow"+str(x))
s2=plate(scene2,b,[
    drw("#cut","mid",dur=.73,note="Divide the **stenotic segment** in the middle."),
    show("#centre"),*slide("apart","mid",.94,.72),to("#upper",y=-37,dur=.72,at=.94),
    to("#lower",y=37,dur=.72,at=.94),hide("#cut,#centre",at=1.04),
    show("#back","slit",dur=1.22,note="Slit opposite walls of the two halves."),
    show("#rear",at=.46),drw("#front",at=1.91,dur=1.13),show("#ant",at=2.3),
    hide("#back,#front,#rear,#ant","slide",dur=.23),
    show("#arrow222,#arrow674",at=.25),
    *slide("slide","slide",.23,1.34),
    to("#upper",y=90,at=.23,dur=1.34),to("#lower",y=-89,at=.23,dur=1.34),
    hide("#arrow222,#arrow674","sew",dur=.18),drw("#seam",dur=.66),
    show("#sew path,#sew ellipse",stagger=.04,dur=.18),
    show("#broad",at=1.2,note="A shorter segment with a **larger lumen**.")
],vb="0 -69 900 1060",defs=gradient("cart",["#ACA28F","#FAF4E0","#EBDBC3","#ADA390"]))

s3=F(*scene3,"lib:images/sabiston-chest/fig-9.2.jpg","Sabiston & Spencer Surgery of the Chest, Fig. 9.2",[
    M("zoom","before",x=.793,y=.266,scale=2.33),
    M("ring","before",x=.793,y=.365,r=.048,note="Before repair · Narrow lumen"),
    M("zoom","after",x=.51,y=.775,scale=2.33),
    M("ring","after",x=.512,y=.747,r=.108,tone="good",note="After the slide · Wider lumen")
])

finish(300, "Ring and sling", [question, answer, DIV, s1, s2, s3, recap])
