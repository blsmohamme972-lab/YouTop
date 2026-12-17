from sb import *
from flow_atlas import *
from clue_atlas import *

question = Q(
    "A two month old with tetralogy of Fallot is blue. {body}Body samples read seventy eight and forty eight percent. {lungs}Lung samples read sixty and a hundred. {ask}How much blood reaches the lungs compared with the body?",
    "A cyanotic infant has **small pulmonary arteries**. Four oxygen saturations are available.",
    "Estimate pulmonary to systemic flow, Qp/Qs.",
    [dict(cue="body", text="Femoral 78% · SVC 48%"), dict(cue="lungs", text="PA 60% · PV 100%")])
answer = A(
    "The ratio is {reveal}three quarters to one. {state}For every four units of flow through the body, only three go through the lungs.",
    ["0.5 : 1", "0.75 : 1", "1.5 : 1", "2 : 1"],
    1, "**Qp/Qs is 0.75**. Pulmonary flow is three quarters of systemic flow.")

scene1 = ("Pair the samples",
          "{out}Start at the femoral artery. {back}Use the upper vena cava to estimate what comes back. {drop}The body takes thirty points of oxygen saturation. {pa}Now enter the lungs at sixty. {pv}Leave at a hundred. {gain}That blood picked up forty points.")
scene2 = ("Why divide 30 by 40?",
          "{body}Each unit of blood gives the body thirty points. Watch four units go by. {count}That adds up to a hundred and twenty. {lung}The lungs replace the same amount. At forty per unit, {three}it only takes three. {ratio}Put lung flow on top.")
recap = R("{key}Divide the body drop by the lung gain. {answer}Three quarters fits a baby with reduced lung flow.",
          [("key", "Body drop **30** ÷ lung gain **40**")], "B · **0.75 : 1**")

# ILLUSTRATIONS
def sample(name,x,y,value,col):
    d = (f"M{x} {y-69} c-12 38 -54 60 -54 99 a54 54 0 0 0 108 0 "
         "c0 -39 -42 -61 -54 -99 Z")
    return group(name,vol(d,col) + gloss(f"M{x-29} {y+22} q3 -11 12 -23",8,.64)
                 + text(x,y+46,value,WHITE,40))


def capillary(y, start, end, lead, value, title, flip=False):
    a,b = ("ven","art") if flip else ("art","ven")
    g = tube(f"M95 {y} H337",60,a)+cut(95,y,60,0,a)
    g += tube(f"M534 {y} H805",60,b)+cut(805,y,60,0,b)
    if flip:
        g += lung(415,y,.49)+lung(485,y,.49,True)
    else:
        for i in range(6):
            g += vol(f"M344 {y-82+i*28} q98 -36 205 -6 l8 24 q-101 -18 -209 8 Z","mus")
    for i in (-1,0,1):
        d=f"M319 {y} C379 {y} 330 {y+54*i} 430 {y+54*i} S498 {y} 577 {y}"
        g += stroke(d,"#774058",12)+stroke(d,"#FFE2C3",7)
    g += sample(start,174,y-30,lead[0],a)+sample(end,726,y-30,lead[1],b)
    g += text(174,y-121,lead[2],INK,38)+text(726,y-121,lead[3],INK,38)
    g += text(450,y-136,title,SEA,44)
    g += route("p"+start,f"M220 {y} H317 C390 {y} 369 {y-53} 450 {y-53} S500 {y} 566 {y} H665")
    g += text(450,y+169,value,INK,50,name="calc"+start)
    return g


g = capillary(238,"fa","svc",("78","48","Femoral","SVC"),"78 − 48 = 30","Body")
g += stroke("M120 463 H780","#C8BCAA",3)
g += capillary(678,"lungin","pv",("60","100","PA","PV"),"100 − 60 = 40","Lungs",True)
s1 = plate(scene1,g,[
    show("#fa","out",note="Each sample is an **oxygen saturation** (%)."),
    stream("pfa","out",WHITE,2.1,5,9),show("#svc","back",note="Use SVC saturation to estimate mixed venous saturation."),
    show("#calcfa","drop",note="Oxygen **given up** per unit of systemic blood."),
    show("#lungin","pa"),stream("plungin","pa",WHITE,2.1,5,9),
    show("#pv","pv"),show("#calclungin","gain",note="Oxygen **picked up** per unit of pulmonary blood.")
])

# Equal horizontal length encodes equal oxygen transfer, each tile is a single flow unit.
g = text(450,93,"Oxygen delivered",RED,45)
g += text(450,438,"Oxygen replaced",BLUE,45,name="gain")
for y,n,col,kind,p in [(128,4,RED,"art","a"),(474,3,BLUE,"ven","b")]:
    width=720//n
    for i in range(n):
        x=90+width*i
        tile=vol(f"M{x+5} {y+18} q0 -18 18 -18 h{width-46} q18 0 18 18 v82 "
                 f"q0 18 -18 18 H{x+23} q-18 0 -18 -18 Z",kind)
        tile+=text(x+width/2,y+79,120//n,WHITE,54)
        g+=group(p+str(i),tile)
    g+=text(450,y+195,f"{n} × {120//n} = 120",col,48,name=p+"total")
g += group("match",stroke("M91 261 V457 M809 261 V457",SEA,5,extra='stroke-dasharray="8 13"'))
g += group("result",text(225,777,"Lungs",BLUE,40)+stroke("M129 796 H321",INK,4)
           +text(225,849,"Body",RED,40)+text(558,817,"=  3 / 4  =  0.75",SEA,57))
s2 = plate(scene2,g,[
    show("#a0,#a1,#a2,#a3","body",stagger=1.06,dur=.55,note="Assume similar hemoglobin at all four sites."),
    show("#atotal","count",note="In steady state, oxygen use equals lung uptake."),
    show("#gain","lung"),show("#b0,#b1,#b2",stagger=1.06,dur=.55,at=.95),
    show("#match,#btotal","three",note="Three lung units replace what four body units used."),
    show("#result","ratio",note="**Qp/Qs** = systemic difference ÷ pulmonary difference.")
])

finish(311, "Where the ratio comes from", [question, answer, DIV, s1, s2, recap])
