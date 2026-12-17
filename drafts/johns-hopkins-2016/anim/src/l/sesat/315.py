from sb import *
from flow_atlas import *
from clue_atlas import *

question = Q(
    "A newborn is blue and struggling to breathe. {down}All four lung veins drain below the diaphragm. That route is blocked. {late}After repair, {ask}which technique may reduce the risk of the veins narrowing later?",
    "A newborn has **obstructed infracardiac TAPVC**.",
    "Which repair may lower the risk of late pulmonary vein obstruction?",
    [dict(cue="down", text="Abnormal venous return"), dict(cue="late", text="Goal · prevent late narrowing")])
answer = A(
    "Choose a {reveal}sutureless repair. {state}The surgeon sews the left atrium to the surrounding tissue, leaving the delicate vein walls free of stitches.",
    ["Keep the vertical vein open", "Sutureless atriopericardial repair", "Use absorbable sutures", "Use a biatrial approach"],
    1, "A **sutureless repair** joins left atrium to pericardium, keeping stitches off pulmonary vein walls.")

scene1 = ("Where a scar matters",
          "{in}Follow the veins to their common chamber. {new}The repair creates a wide opening into the left atrium. {seam}A seam right on the veins can heal with scar tissue. {scar}Watch how a contracting scar could narrow the return path.")
scene2 = ("Move the seam outward",
          "{wide}Here is the opened chamber again. {rim}See the tissue surrounding it? That is the pericardium. {sew}The atrial edge is stitched to that outer rim. {clear}The four vein openings stay inside the seam, away from the needle.")
scene3 = ("Find the stitch line",
          "{vein}Find the opened pulmonary veins in the surgical drawing. {outer}Now trace the outer edge. That is where the stitches go.")
recap = R("{key}There are still stitches. What matters is where they sit. {answer}Keep them off the vein walls.",
          [("key", "**Atrium to pericardium** around the veins")], "B · **Sutureless repair**")

# ILLUSTRATIONS
def seam(name,rx,ry,count):
    out=""
    for i in range(count):
        a=2*i*3.14159/count
        x,y=450+rx*cos(a),440+ry*sin(a)
        d=(f"M{x-16*cos(a)+6*sin(a):.1f} {y-16*sin(a):.1f} "
           f"l{32*cos(a)-12*sin(a):.1f} {32*sin(a)+12*cos(a):.1f}")
        out+=group("",stroke(d,"#4A3120",11)+stroke(d,HONEY,6))
    return group(name,out)


def field():
    g=shadow(y=803)
    g+=vol("M219 162 Q468 26 696 186 Q800 470 662 702 Q441 848 241 692 Q88 408 219 162 Z","tis")
    g+=four_veins()
    # Veins pierce the pericardial floor inside the suture line.
    g+=disk(450,440,277,paint("tissue"),"#B28555",4,ry=245)
    for s in (-1,1):
        for t in (-1,1):
            g+=stroke(f"M{450+s*252} {440+t*132} l{-145*s} {-83*t}",ROSE,42,extra='opacity=".24"')
    g+=disk(450,440,187,paint("pink"),ROSE,5,ry=139)
    g+=label("",450,64,"Pulmonary veins",None,RED,44)
    return g


def window():
    g=disk(450,440,168,"#852D3B","#FFC7A7",11,ry=119)
    for x in (353,547):
        for y in (387,493):
            g+=disk(x,y,43,"#510F28","#F18B71",7,ry=34)
            g+=gloss(f"M{x-27} {y+22} q24 22 55 -1",5,.55)
    return group("window",g)


g=field()+window()+seam("seam",169,120,24)
g+=label("common",450,850,"Venous confluence",(453,570),RED)
g+=label("open",450,850,"Wide opening",(448,511),SEA)
g+=label("direct",450,850,"Seam on the vein wall",(483,558),GOLD)
g+=label("scar",450,850,"Possible late narrowing",(492,494),RED)
g+=disk(450,440,168,"none","#F1CBA4",26,"scarline",ry=119)
s1=plate(scene1,g,[
    show("#common","in"),*tributaries("in","new"),
    hide("#common","new"),show("#window,#open",note="The four veins share a single outlet."),
    hide("#open","seam"),show("#seam > g",stagger=.077,dur=.23),show("#direct",at=.9),
    hide("#direct","scar"),show("#scarline"),to("#window,#scarline,#seam",scale=.51,svgOrigin="450 440",at=.45,dur=1.75),
    show("#scar",at=2.27,note="Scar contraction can reduce the area available for blood flow.")
])

g=field()+window()+disk(450,440,249,"none","#AE6352",47,"margin",ry=224)
g+=disk(450,440,249,"none","#F19A85",35,"edge",ry=224)
g+=seam("outer",249,224,32)
g+=label("rim",450,837,"Pericardium",(521,644),GOLD)
g+=label("sewn",450,837,"Atrial edge",(521,650),RED)
g+=label("free",450,837,"Stitch-free vein walls",(551,508),SEA)
g+=focus("ostia",450,440,172,126)
s2=plate(scene2,g,[
    show("#window","wide"),show("#rim","rim",note="Use the tissue **around** the opened veins."),
    hide("#rim","sew"),show("#margin,#edge",dur=.61),
    show("#outer > g",stagger=.075,at=.7,dur=.23),show("#sewn",at=.56),
    hide("#sewn","clear"),show("#ostia,#free",note="The pulmonary venous openings lie **inside** the suture line.")
])
s3 = F(*scene3,"lib:images/mavroudis-pediatric/fig-35.11.jpg",
       "Mavroudis, Pediatric Cardiac Surgery, Fig. 35.11d",[
           M("ring","vein",x=.858,y=.682,r=.043,note="The opened vein lies on the lung side of the repair."),
           M("pointer","outer",x=.815,y=.764,note="Atrial wall joins **pericardium** here.")
       ],crop=dict(x=.49,y=.50,w=.51,h=.5))

finish(315, "Where the stitches go", [question, answer, DIV, s1, s2, s3, recap])
