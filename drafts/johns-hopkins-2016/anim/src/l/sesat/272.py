from sb import *
from flow_atlas import *

question = Q(
    "After repair of a common arterial trunk, a newborn has moderate valve leakage. One of four cusps is much too small. {ask}How could the surgeon repair this valve?",
    "One **deficient cusp** leaves a quadricuspid truncal valve leaking.", "Which repair fits this valve?", ['Newborn', 'Moderate regurgitation'])
answer = A(
    "The answer is {reveal}B. {state}Excise the deficient cusp and reduce the annulus at that site.",
    ['Homograft root replacement', 'Leaflet excision and annuloplasty', 'Leaflet extension', 'Ross procedure'],
    1, "**Cusp excision and annuloplasty** bring three working cusps together.")

scene1 = ("Watch the free edges",
          "{open}Look down into the open valve. {close}When forward flow stops, the leaflets should meet in the middle. {small}Follow the small gold cusp. Its edge falls short. {gap}That dark gap lets blood fall back into the ventricle.")

scene2 = ("From four cusps to three",
          "{remove}Remove the deficient cusp. {wide}Does that alone stop the leak? The gap is even wider. {sew}Now draw the two attachment points together. {meet}The remaining three cusps can meet along a common seam. {cycle}Watch them open and close again.")

recap = R("{key}Excision removes the short cusp. {answer}Annuloplasty closes the gap it leaves behind.",
          [("key", "Aim for **three edges that meet**")], "B · **Excision and annuloplasty**")

# A common parametrisation keeps the commissures and all free margins attached
# during opening, excision and annular reduction.
def xy(angle, radius):
    return (450+radius*cos(radians(angle)), 469+radius*sin(radians(angle)))


def point(pair):
    return "%.1f %.1f" % pair


def blend(a,b,t):
    return tuple((1-t)*x+t*y for x,y in zip(a,b))


def cusp(i, state):
    fixed = state.startswith("three")
    wide = state.endswith("open")
    radius = 254 if fixed else 296
    a,b = ([-90,30,150,270] if fixed else [-62,39,141,242,298])[i:i+2]
    mid = (a+b)/2
    start,end = xy(a,radius),xy(b,radius)
    # Cubic approximation to the circular attachment line.
    k=4/3*sin(radians((b-a)/4))/cos(radians((b-a)/4))
    c1 = xy(a+90,radius*k)
    c2 = xy(b-90,radius*k)
    c1 = (c1[0]+start[0]-450,c1[1]+start[1]-469)
    c2 = (c2[0]+end[0]-450,c2[1]+end[1]-469)
    h = (222 if i==3 else radius*.63) if wide else (122 if i==3 else 0)
    tip=xy(mid,h)
    def edge(t):
        p=xy(mid,h+(radius-h)*t)
        c=blend(end,p,.54)
        d=blend(start,p,.54)
        bend=(.32 if wide else .05)+.54*t
        c=blend(c,xy(b-(b-a)*.21,radius),bend)
        d=blend(d,xy(a+(b-a)*.21,radius),bend)
        return f"Q{point(c)} {point(p)} Q{point(d)} {point(start)}"
    return [f"M{point(start)} C{point(c1)} {point(c2)} {point(end)} "+edge(0)+" Z",
            *[f"M{point(end)} "+edge(t) for t in (.019,.12,.31,.53,.74)]]


def valve(state):
    out = shadow(450,833,347,39)
    out += group("annulus",disk(450,469,360,paint("pink"),"#8E4042",5)
                 + disk(450,469,333,"none","#FFB6A1",24)
                 + disk(450,469,310,"#622237","#8F3F47",15)
                 + disk(450,469,348,"none","#87383B",3,extra='stroke-dasharray="3 12"'))
    for i in range(4):
        p=cusp(i,state)
        parts=area(p[0], paint("golden" if i==3 else "tissue"),"#895C3C",5)
        for j,d in enumerate(p[1:]):
            parts+=stroke(d,WHITE if j%2==0 else "#B37949",8 if not j else 3,
                          extra=f'opacity="{.87 if not j else .35}"')
        out+=group(f"cusp{i}",parts)
    return out


def flex(state, cue, time, delay=0, count=3):
    steps=[]
    for i in range(count):
        for j,d in enumerate(cusp(i,state)):
            steps.append(shape(f"#cusp{i} path:nth-child({j+1})",d,cue,time,at=delay))
    return steps


defs=gradient("golden",["#FFF7A3","#FFCA42","#CE7319"],True)
a = valve("four-open")
a += label("tiny",450,78,"Deficient cusp",(451,275),GOLD)
a += label("leak",445,78,"Residual gap",(451,385),RED)
a += disk(450,395,55,"none","#FF4F3B",7,"halo",ry=65)
a += label("count",450,78,"Four cusps")
for j,angle in enumerate([-11,90,191,270]):
    x,y=xy(angle,262 if j==3 else 247)
    a+=text(round(x),round(y)+14,[2,3,4,1][j],INK,40,name="count"+str(j))
s1=plate(scene1,a,[
    show("#count,#count0,#count1,#count2,#count3","open",stagger=.15,
         note="View from above during ejection."),
    hide("#count,#count0,#count1,#count2,#count3","close"),
    *flex("four-closed","close",1.45,.32,4),
    show("#tiny","small",note="One free edge falls short of the centre."),
    *move_label("tiny","leak","gap",note="Blood can leak through this **gap**."),
    show("#halo",at=.32),pulse("#halo",times=2,at=.76,scale=1.12)
],defs=defs)

b=valve("four-closed")
for i,angle in enumerate([242,298]):
    x,y=xy(angle,295)
    b+=disk(round(x),round(y),16,SEA,WHITE,5,"pin"+str(i))
b+=stroke("M311 209 Q450 36 589 209",SEA,7,"thread")
b+=stitches("knots",450,161,450,228,4,19)
b+=label("excision",445,78,"Excise the small cusp",color=RED)
b+=label("join",450,75,"Reduce the annulus",color=SEA)
b+=label("done",450,79,"Three cusps meet",color=SEA)
s2=plate(scene2,b,[
    show("#excision","remove",note="Keep the three healthy cusps."),
    to("#cusp3",x=185,y=-142,rotation=15,svgOrigin="450 290",dur=1.33),
    hide("#cusp3",at=.9,dur=.55),hide("#excision","wide"),
    show("#pin0,#pin1",at=.42,note="The attachment points are still far apart."),
    drw("#thread",at=1.06,dur=1.58),
    show("#join","sew",note="Tighten the annulus at the excision site."),
    to("#annulus",scale=.858,svgOrigin="450 469",dur=1.79),
    *flex("three-closed","sew",1.79),
    shape("#thread","M446 215 Q450 174 454 215",dur=1.79),
    to("#pin0",x=134,y=6,dur=1.79),to("#pin1",x=-134,y=6,dur=1.79),
    hide("#thread,#pin0,#pin1",at=1.78),show("#knots",at=1.74),
    *move_label("join","done","meet",note="Look for a continuous line of contact."),
    *flex("three-open","cycle",.65),*flex("three-closed","cycle",.69,.94),
],defs=defs)

s3=F("The surgical view",
     "{first}Here is the small cusp in the open root. {last}Look for the sutures that bring the wall together after excision.",
     "lib:images/kirklin-5e/fig-54.36.jpg","Kirklin/Barratt-Boyes Cardiac Surgery, Fig. 54.36",[
     M("zoom","first",x=.196,y=.51,scale=1.65),
     M("ring","first",x=.176,y=.476,r=.026),
     M("zoom","last",x=.531,y=.835,scale=1.85),
     M("ring","last",x=.506,y=.728,r=.038,tone="good")
],crop=dict(x=0,y=.18,w=.72,h=.82))
finish(272, "Truncal valve repair", [question, answer, DIV, s1, s2, s3, recap])
