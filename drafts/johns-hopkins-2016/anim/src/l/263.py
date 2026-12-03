from sb import *

DX = lambda d: 100 + d * 100
ticks = "".join(f'<path class="thin" d="M{DX(d)} 262 L{DX(d)} 282"/><text class="s" x="{DX(d)}" y="318" text-anchor="middle">{d}</text>' for d in range(8))
BARS = [("b1", 150, 250, "about +5", "30%", "good"), ("b2", 300, 16, "almost 0", "55%", "s"), ("b3", 520, 30, "little", "day 1", "s"), ("b4", 670, 250, "about +5", "day 6", "good")]
bars = ""
for i, x, h, val, name, cls in BARS:
    fill = "sysB" if h > 100 else "neutral"
    bars += (f'<rect id="{i}" class="{fill}" x="{x}" y="800" width="90" height="0"/><text id="v-{i}" class="{cls}" x="{x + 45}" y="{800 - h - 16}" text-anchor="middle">{val}</text>'
             f'<text class="s" x="{x + 45}" y="840" text-anchor="middle">{name}</text>')
svg = SVG("0 0 900 920", f"""
  <text class="mono" x="100" y="70">DAYS AFTER REPERFUSION</text>
  <rect id="hot" x="100" y="150" width="400" height="112" fill="url(#hatch-accent)"/>
  <g id="l-hot"><text class="bad" x="300" y="130" text-anchor="middle">inflamed: cells do not last</text></g>
  <path class="axis" d="M100 262 L820 262"/>{ticks}
  <g id="inf"><circle class="sysA" cx="200" cy="206" r="34"/><text class="s" x="200" y="216" text-anchor="middle">cells</text></g>
  <text class="mono" x="100" y="430">GAIN IN LVEF OVER PLACEBO (POINTS)</text>
  <path class="axis" d="M100 800 L820 800"/>
  {bars}
  <text x="270" y="890" text-anchor="middle">baseline LVEF</text><text x="640" y="890" text-anchor="middle">day cells given</text>
""")
def grow(i, h, cue=None, **kw):
    return [to("#" + i, cue, attr={"y": 800 - h, "height": h}, dur=0.9, ease="power2.out", **kw), show("#v-" + i, at=0.7)]

save(263, "Cell therapy for heart failure", "53.3", [
 Q("The question. In the REPAIR-AMI trial of bone marrow cells after acute myocardial infarction, which patient would gain the most ejection fraction, compared with placebo?",
   "Based on **REPAIR-AMI**, which patient has the **greatest improvement in LVEF** from BMC therapy?"),
 A("The correct answer is {reveal}C. {state}A baseline ejection fraction of 30 percent, with the cells given 6 days after the infarction.",
   ["Baseline LVEF 30 percent, cells given within 12 h of infarction", "Baseline LVEF 30 percent, cells given 1 day after infarction", "Baseline LVEF 30 percent, cells given 6 days after infarction",
    "Baseline LVEF 55 percent, cells given 1 day after infarction", "Baseline LVEF 55 percent, cells given 6 days after infarction"], 2,
   "Greatest gain: **low baseline LVEF**, and cells given **after day 4**."),
 DIV,
 D("When, and in whom",
   "{t}In REPAIR-AMI, bone marrow cells were infused into the infarct artery, 3 to 7 days after reperfusion. {e}In the first 4 days the infarct is inflamed, and cells given then added little. {l}After day 4 they added about 5 points. {b}And the gain was in ventricles below the median, about 49 percent. A ventricle at 55 has little to regain.",
   svg,
   [show("#inf", "t", pop=True, note="Intracoronary bone marrow cells, 3 to 7 days after reperfusion."),
    show("#hot", "e", note="Days 0 to 4: a hostile, inflamed infarct."), show("#l-hot", at=0.3)] + grow("b3", 30, at=1.2)
   + [to("#inf", "l", x=500, dur=1.3, ease="power2.inOut", note="After day 4: the cells last and help.")] + grow("b4", 250, at=1.0)
   + grow("b1", 250, "b", note="Benefit only below the median LVEF of about 49 percent.") + grow("b2", 16, at=1.4)),
 WN("{a}Within 12 hours is too early, {b}and so is day 1: the cells meet a hostile infarct. {e}On day 6 with an ejection fraction of 55, the timing is right, but the ventricle has little to gain.",
    [W("a", 0, "Within 12 hours: **too early**"), W("b", 1, "Day 1: **still too early**"), W("e", 4, "LVEF 55 percent: **little to gain**")]),
 R("Take home. {a}Sick ventricle, and patience: wait until after day 4. {answer}Baseline ejection fraction 30 percent, cells given on day 6.",
   [("a", "**Low LVEF** and **late infusion** gain the most")],
   "C · **LVEF 30 percent, cells on day 6**"),
])
