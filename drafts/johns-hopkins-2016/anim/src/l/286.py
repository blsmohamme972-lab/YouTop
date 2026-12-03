from sb import *
from atlas import *

FL = "M286 326 C320 384 392 440 498 458 C500 474 498 488 494 502 C506 540 514 600 516 660 C520 740 534 800 548 842"
FR = "M286 326 C320 384 392 440 498 458 C500 474 498 488 494 502 C474 560 462 640 464 700 C440 716 400 720 364 712"
svg = SVG("-110 40 1030 950", f"""
  {DEFS}{heart()}{conduction()}
  <g id="patch"><path d="M450 536 C444 500 456 462 474 436 C484 440 486 446 482 452 C468 478 462 508 466 536 Z" fill="#FBF9F4" stroke="#6F6A60" stroke-width="3.5"/><path d="M477 446 C464 474 460 506 462 534" fill="none" stroke="#25282D" stroke-width="3" stroke-dasharray="3 9"/></g>
  <circle id="oed" cx="488" cy="490" r="50" fill="#E8472A" opacity=".55" filter="url(#soft)"/>
  <path id="fi" fill="none" stroke="none" d="{COND['inter']}"/><path id="fl" fill="none" stroke="none" d="{FL}"/><path id="fr" fill="none" stroke="none" d="{FR}"/>
  <path id="fp" fill="none" stroke="none" d="M262 610 C300 770 440 890 500 892 C620 880 720 700 730 560"/>
  <g id="l-sa"><path class="lead" d="M264 326 L60 326"/><circle class="dot" cx="60" cy="326" r="5"/><text class="s" x="48" y="334" text-anchor="end">sinus node</text></g>
  <g id="l-av"><path class="lead" d="M480 462 L60 462"/><circle class="dot" cx="60" cy="462" r="5"/><text class="s" x="48" y="456" text-anchor="end">AV node,</text><text class="s" x="48" y="488" text-anchor="end">bundle of His</text></g>
  <g id="l-b"><text class="bad big" x="-96" y="840">Complete AV block</text><text class="s" x="-96" y="880">atria and ventricles cut off</text></g>
  <g id="wire"><path id="wr" d="M-96 600 C40 560 150 640 258 610" fill="none" stroke="#565A61" stroke-width="5" stroke-linecap="round"/><circle id="tip" cx="262" cy="610" r="10" fill="#E6B94F" stroke="#7A5A12" stroke-width="3"/></g>
  <text id="l-w" class="s" x="-96" y="566">pacing wire</text>
  <g id="l-d"><text class="good big" x="-96" y="840">7 to 10 days</text><text class="s" x="-96" y="880">conduction returns</text></g>
  <g id="l-pm"><text class="s" x="-96" y="936">if not: permanent pacemaker</text></g>
""")
LAB = ["#l-sa", "#l-av", "#l-b", "#wire", "#l-w", "#l-d", "#l-pm"]

save(286, "Postoperative arrhythmias", "60.1", [
 Q("The question. Which is correct regarding postoperative arrhythmias?",
   "Which is correct regarding **postoperative arrhythmias** after congenital heart surgery?"),
 A("The correct answer is {reveal}C. {state}Most postoperative complete A V block is temporary.",
   ["The incidence is 5 to 10 percent", "JET typically occurs after the first 24 h", "Most cases of postoperative complete AV block are temporary",
    "VT is a narrow complex tachycardia", "Prolonged aortic cross-clamp time is not a risk factor"], 2,
   "Most postoperative **complete AV block is temporary**."),
 DIV,
 D("One bridge only",
   "{n}Each beat starts in the sinus node. {av}It reaches the ventricles by one bridge only: the A V node and the bundle of His. {p}A septal patch is stitched right beside it. {o}Swelling or a stitch can silence the bridge: complete A V block.",
   svg,
   [pulse("#sa", "n", note="The beat starts in the sinus node."), flow("#fi", at=0.1, count=3, dur=1.0, color="#FBF9F4", r=8), show("#l-sa", at=0.3),
    pulse("#av", "av", note="The AV node and the bundle of His: the only way down."), flow("#fl", at=0.1, count=3, dur=1.8, color="#FBF9F4", r=8), flow("#fr", at=0.1, count=3, dur=1.8, color="#FBF9F4", r=8), show("#l-av", at=0.3),
    show("#patch", "p", note="A septal defect is patched right beside the bundle."), pulse("#patch", at=0.6),
    show("#oed", "o", dur=0.9, note="Swelling, bleeding or a stitch blocks conduction."), to("#c-his, #c-rbb, #c-lbb, #c-lf", at=0.5, stroke="#B9B2A4", dur=0.8),
    flow("#fi", at=0.8, count=4, dur=1.0, color="#FBF9F4", r=8), show("#l-b", at=1.2)],
   hidden=["#patch", "#oed"] + LAB),
 D("Bridging the gap",
   "{w}Temporary pacing wires keep the ventricles beating. {d}As the swelling settles, conduction usually returns within seven to ten days. {pm}Only if it does not, a permanent pacemaker is placed.",
   svg.replace('stroke="#F2CB5C" stroke-width="6"', 'stroke="#B9B2A4" stroke-width="6"').replace('stroke="#F2CB5C" stroke-width="5"', 'stroke="#B9B2A4" stroke-width="5"').replace('stroke="#F2CB5C" stroke-width="8"', 'stroke="#B9B2A4" stroke-width="8"'),
   [show("#wire", "w", note="Temporary pacing wires drive the ventricles meanwhile."), show("#l-w", at=0.2), pulse("#tip", at=0.5), flow("#fp", at=0.6, until="d", count=3, dur=1.4, color="#E6B94F", r=9),
    hide("#oed", "d", dur=1.6, note="The swelling settles and conduction returns."), to("#c-his, #c-rbb, #c-lbb, #c-lf", at=0.8, stroke="#F2CB5C", dur=0.8),
    flow("#fl", at=1.5, until="pm", count=3, dur=1.8, color="#FBF9F4", r=8), flow("#fr", at=1.5, until="pm", count=3, dur=1.8, color="#FBF9F4", r=8), show("#l-d", at=1.6),
    show("#l-pm", "pm", note="No return by then: a permanent pacemaker.")],
   hidden=["#l-sa", "#l-av", "#l-b", "#wire", "#l-w", "#l-d", "#l-pm"]),
 WN("{a}Arrhythmias are common, well over ten percent. {b}J E T starts within the first twenty four hours. {d}V T is a wide complex rhythm. {e}And a long cross clamp time is a risk factor.",
    [W("a", 0, "Common: **well over 10 percent**"), W("b", 1, "JET starts **within the first 24 h**"), W("d", 3, "VT is **wide complex**"), W("e", 4, "Long cross-clamp time **is** a risk factor")]),
 R("Take home. {a}Swelling beside the bundle settles. {answer}Most postoperative complete A V block is temporary.",
   [("a", "Swelling near the bundle of His **settles in 7 to 10 days**")],
   "C · **Most complete AV block is temporary**"),
])
