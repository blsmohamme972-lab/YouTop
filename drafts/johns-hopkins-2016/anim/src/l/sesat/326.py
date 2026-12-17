from sb import *
from flow_atlas import *
from clue_atlas import *

question = Q(
    "Two hours after a ventricular defect is closed, a toddler becomes hypotensive. {rate}The heart rate is a hundred and eighty. {cvp}Look at those sharp peaks in central venous pressure. {ask}What makes them so tall?",
    "A **17-month-old** becomes hypotensive after VSD repair. The venous trace shows large peaks.",
    "Which waveform explains the peaks?",
    [dict(cue="rate", text="HR 180/min"), dict(cue="cvp", text="BP 63/42 mmHg")])
answer = A(
    "These are {reveal}cannon A waves. {state}The atrium contracts when the tricuspid valve is already closed. The two chambers have lost their timing.",
    ["Cannon A waves from lost AV synchrony", "Dominant A waves from tricuspid stenosis",
     "Dominant V waves from tricuspid regurgitation", "Exaggerated x descent from tamponade"],
    0, "**Cannon A waves** occur when the right atrium contracts against a closed tricuspid valve.")

scene1 = ("Read the bedside trace",
          "{trace}Find the central venous pressure line. {peak}Follow it up to this narrow peak. {again}There it is again. To understand that pressure pulse, slow the heartbeat down.")
scene2 = ("When the timing is right",
          "{open}Here the tricuspid valve is open. {squeeze}The right atrium squeezes and blood moves forward into the ventricle. {small}That makes a small pressure wave. {close}Only then does the ventricle squeeze the valve shut.")
scene3 = ("When the beats collide",
          "{shut}This time the ventricle squeezes first. The valve shuts. {hit}Now the atrium contracts. With the exit closed, {back}pressure travels back into the veins. {spike}See the difference in height? That sudden spike is the cannon A wave.")
recap = R("{key}Ask what the valve was doing when the atrium squeezed. {answer}It was closed. That is the timing problem.",
          [("key", "**Atrial contraction** against a closed valve")], "A · **Cannon A waves**")

# ILLUSTRATIONS
# Keep the source scale and the lower LAP lead visible. Coordinates refer to the 941×362 original.
s1=F(*scene1,"../../../.content/books/sesat-13/media/figure-q0326.png",
     "SESATS 13, Q326 · postoperative monitor",[
         M("box","trace",x=.002,y=.631,w=.302,h=.134,note="Read the **CVP** trace, one row above LAP."),
         M("ring","peak",x=.119,y=.698,r=.020,note="Follow the rapid rise in central venous pressure."),
         M("ring","again",x=.172,y=.696,r=.021,note="The next beat shows the same abrupt pressure rise.")
     ],crop=dict(x=0,y=.225,w=.354,h=.772))

# Both beats use the same pressure baseline and vertical scale.
SMALL = "M100 813 H261 C336 813 346 757 425 757 C507 757 505 813 587 813 H786"
TALL = "M100 813 H309 C389 813 391 653 425 653 C462 653 465 813 554 813 H786"
SHUT_L = "M308 361 Q390 327 443 369"
SHUT_R = "M576 361 Q503 327 443 369"


def beat(high):
    g=tube("M413 40 Q405 82 412 189",101,"ven")+cut(413,40,101,90,"ven")
    g+=ventricle(443,451,.80,False,"rv")
    g+=group("ra",vol("M314 346 C175 336 184 90 332 104 Q518 67 599 162 Q694 280 570 349 Z","mus")
             +disk(424,230,176,paint("bluepool"),VEIN,4,ry=102))
    g+=area("M306 243 Q442 269 576 237 L546 438 Q441 506 349 442 Z",paint("bluepool"))
    g+=text(346,213,"RA",BLUE,44)+text(468,523,"RV",BLUE,44)
    g+=leaflet("M308 361 Q375 344 381 439","left")+leaflet("M576 361 Q513 344 506 439","right")
    g+=label("open",710,285,"Open",(475,355),SEA,43)
    g+=label("shut",709,290,"Closed",(447,365),RED,43)
    g+=route("through","M421 146 Q454 308 440 512")
    g+=route("caval","M443 342 Q402 184 415 43")
    g+=group("squeeze",stroke("M134 121 L193 166 L134 211 M723 121 L668 166 L723 211",GOLD,19))
    for y in [653,706,759,813]:
        g+=stroke(f"M100 {y} H786","#C8BBB1",3,extra='stroke-dasharray="6 10"')
    g+=stroke("M100 637 V829 H805",INK,4)
    g+=text(95,590,"CVP",BLUE,44,anchor="start")
    g+=text(786,881,"Time →",INK,37,anchor="end")
    if high:
        g+=stroke(SMALL,"#97ADBB",7,extra='stroke-dasharray="10 12"')
    g+=stroke(TALL if high else SMALL, RED if high else SEA,12,"pressure")
    g+=focus("dot",425,653 if high else 757,22)
    g+=text(675,707 if high else 722,"Cannon A" if high else "Small A",RED if high else SEA,43,name="wave")
    return g


def close_valve(cue, delay):
    return [to("#rv",cue,scale=.86,svgOrigin="443 361",dur=.78,at=delay),
            shape("#left path",SHUT_L,cue,.50,at=delay),
            shape("#right path",SHUT_R,cue,.50,at=delay),
            show("#shut",cue,at=delay+.52)]


def contract(cue):
    return [show("#squeeze",cue,dur=.36),
            to("#ra",cue,scaleX=.79,scaleY=.85,svgOrigin="421 329",dur=1.15,at=.12),
            hide("#squeeze",cue,at=1.44,dur=.33)]


s2=plate(scene2,beat(False),[
    show("#open","open",note="Normal timing · the atrium contracts **first**."),
    *contract("squeeze"),stream("through","squeeze",WHITE,1.42,5,12,until="small"),
    drw("#pressure","squeeze",dur=3.4),show("#dot,#wave","small",note="Atrial contraction produces the normal **a wave**."),
    hide("#open","close"),*close_valve("close",.49)
])
s3=plate(scene3,beat(True),[
    *close_valve("shut",.79),*contract("hit"),
    drw("#pressure","hit",at=1.72,dur=4.4,note="The atrium pushes against a closed tricuspid valve."),
    stream("caval","back",HONEY,1.35,6,13,until="spike"),
    show("#dot,#wave","spike",note="The **cannon a wave** towers over the normal wave in gray.")
],hidden=["#open"])

finish(326, "The spike on the monitor", [question, answer, DIV, s1, s2, s3, recap])
