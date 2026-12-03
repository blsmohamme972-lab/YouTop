from sb import *
from atlas import *

sw = SVG("-110 30 1110 900", f"""
  {ext("tga")}
  <path id="c1" d="M440 400 L560 372" fill="none" stroke="#25282D" stroke-width="5" stroke-dasharray="4 10" stroke-linecap="round"/><path id="c2" d="M584 420 L690 400" fill="none" stroke="#25282D" stroke-width="5" stroke-dasharray="4 10" stroke-linecap="round"/>
  <g id="swap"><path d="M520 340 C560 300 610 300 640 350" fill="none" stroke="#25282D" stroke-width="5" stroke-linecap="round"/><path d="M626 336 L642 354 L650 330" fill="none" stroke="#25282D" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>
  <g id="l-n"><path class="lead" d="M612 470 L880 640"/><circle class="dot" cx="880" cy="640" r="5"/><text class="s" x="770" y="680">old pulmonary</text><text class="s" x="770" y="712">root =</text><text class="good" x="770" y="748">new aortic root</text></g>
  <g id="l-s"><text class="s" x="-96" y="150">arterial switch:</text><text class="s" x="-96" y="182">the arteries are</text><text class="s" x="-96" y="214">exchanged above</text><text class="s" x="-96" y="246">the valves</text></g>
""")
A0 = dict(cx=880, a=84, s=136, j=92); A1 = dict(cx=880, a=104, s=170, j=126)
L0, R0 = cusp_d(880, 640, 84, "closed"); L1, R1 = cusp_d(880, 640, 104, "leak")
two = SVG("60 60 1160 900", f"""
  {DEFS}{root(cx=330, a=72, s=116, j=78, ident="ra")}{root(ident="rb", **A0)}
  <path id="jet" fill="none" stroke="none" d="M880 520 L880 860"/>
  <text x="330" y="930" text-anchor="middle">simple transposition</text><text x="880" y="930" text-anchor="middle">DORV, Taussig-Bing</text>
  <g id="l-b"><path class="lead" d="M1010 520 L1090 430"/><circle class="dot" cx="1090" cy="430" r="5"/><text class="s" x="1040" y="380">a larger</text><text class="s" x="1040" y="412">root</text></g>
  <g id="l-l"><text class="bad big" x="880" y="96" text-anchor="middle">Dilates, and leaks</text></g>
""")

save(340, "Double outlet right ventricle", "71.5", [
 Q("The question. Which is true regarding outcomes after repair of double outlet right ventricle?",
   "Which is true regarding **outcomes after repair of DORV**?"),
 A("The correct answer is {reveal}C. {state}After an arterial switch, the new aortic valve leaks more often in double outlet right ventricle than in simple transposition.",
   ["Early mortality is 10 to 15 percent", "The REV procedure reduces RV size over time", "Neoaortic regurgitation after arterial switch: commoner in DORV than simple transposition",
    "AV septal defects are not a risk factor for early mortality", "Subaortic obstruction occurs in less than 10 percent"], 2,
   "**Neoaortic regurgitation** is more common after the switch for DORV."),
 DIV,
 D("The root that stays behind",
   "{s}In the arterial switch, the two great arteries are divided above their valves, and exchanged. {n}The old pulmonary root stays where it is, and becomes the new aortic root.",
   sw,
   [show("#c1, #c2", "s", stagger=0.3, note="Arterial switch: the great arteries are transected and exchanged."), show("#swap", at=0.9), show("#l-s", at=0.4),
    show("#l-n", "n", note="The native pulmonary root becomes the neoaortic root."), pulse("#pa", at=0.4)],
   hidden=["#c1", "#c2", "#swap", "#l-n", "#l-s"]),
 D("Why this one leaks",
   "{t}After simple transposition, that root is of ordinary size. {d}In the Taussig Bing heart, the pulmonary root is often larger than the aortic, and the arteries lie side by side. {l}Under systemic pressure, the new root dilates, and its valve leaks more often.",
   two,
   [pulse("#ra", "t", note="Simple transposition: a neoaortic root of ordinary size."),
    pulse("#rb", "d", note="Taussig-Bing: the pulmonary root is often larger than the aortic root."), show("#l-b", at=0.4),
    to("#rb path", "l", attr={"d": root_d(880, 640, 104, 170, 126, 120)}, dur=2.0, note="The neoaortic root dilates and the valve regurgitates."), hide("#l-b", dur=0.3),
    to("#rbL path", attr={"d": L1}, dur=2.0), to("#rbR path", attr={"d": R1}, dur=2.0), to("#rblc, #rbrc", opacity=0, dur=0.4),
    flow("#jet", at=1.6, count=7, dur=1.2, color="#E8472A", r=9), show("#l-l", at=1.4)],
   hidden=["#l-b", "#l-l"]),
 WN("{a}Early mortality is now about five percent. {d}Atrioventricular septal defects do raise the risk. {e}And subaortic obstruction recurs in more than ten percent of tunnel repairs.",
    [W("a", 0, "Early mortality: about **5 percent**"), W("d", 3, "AV septal defects **raise** the risk"), W("e", 4, "Subaortic obstruction: **over 10 percent**")]),
 R("Take home. {a}A large pulmonary root makes a new aortic root that stretches. {answer}Neoaortic regurgitation is more common after the switch for double outlet right ventricle.",
   [("a", "Taussig-Bing: **larger pulmonary root**, side-by-side arteries")],
   "C · **More neoaortic regurgitation in DORV**"),
])
