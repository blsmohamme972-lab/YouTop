from sb import *

T0, B0 = "M80 500 L820 500", "M80 660 L820 660"                      # CAV: intima of the top and bottom wall
T1, B1 = "M80 545 L820 560", "M80 615 L820 600"
svg = SVG("0 0 900 860", f"""
  <text class="mono" x="450" y="60" text-anchor="middle">ORDINARY ATHEROSCLEROSIS</text>
  <rect class="red" x="80" y="110" width="740" height="150" opacity=".85"/>
  <path class="ln-neutral" style="stroke:#99675F" stroke-width="16" d="M80 110 L820 110 M80 260 L820 260"/>
  <path id="plq" class="sysA" d="M250 118 C300 118 330 118 380 118 C360 118 330 118 250 118 Z"/>
  <text id="l-plq" class="s" x="450" y="320" text-anchor="middle">focal, eccentric, proximal: a stent or a graft can fix it</text>

  <text class="mono" x="450" y="440" text-anchor="middle">ALLOGRAFT VASCULOPATHY</text>
  <rect class="red" x="80" y="490" width="740" height="180" opacity=".85"/>
  <path id="it" class="ln-accent" stroke-width="20" style="stroke:#F3F0EA" d="{T0}"/>
  <rect id="thT" class="accent" x="80" y="490" width="740" height="6" style="stroke:none"/>
  <rect id="thB" class="accent" x="80" y="664" width="740" height="6" style="stroke:none"/>
  <path class="ln-neutral" style="stroke:#99675F" stroke-width="16" d="M80 490 L820 490 M80 670 L820 670"/>
  <text id="l-cav" class="s" x="450" y="730" text-anchor="middle">diffuse, concentric, the whole length, to the smallest branches</text>
  <text id="l-no" class="bad big" x="450" y="800" text-anchor="middle">Nothing focal to bypass or stent</text>
""").replace(f'<path id="it" class="ln-accent" stroke-width="20" style="stroke:#F3F0EA" d="{T0}"/>\n', "")

save(250, "Cardiac allograft vasculopathy", "50.5", [
 Q("The question. At 5 years after cardiac transplantation, what percentage of recipients will have cardiac allograft vasculopathy?",
   "At **5 years** after cardiac transplantation, what percentage of recipients will have **CAV**?"),
 A("The correct answer is {reveal}C: 30 percent. {state}About a third of recipients have allograft vasculopathy at 5 years.",
   ["10 percent", "20 percent", "30 percent", "40 percent", "50 percent"], 2,
   "About **30 percent** of heart recipients have allograft vasculopathy at **5 years**."),
 DIV,
 D("Not ordinary coronary disease",
   "{a}Ordinary atherosclerosis makes focal plaques, on one side of a proximal artery. {c}Allograft vasculopathy is different. The immune system thickens the intima all the way round, along the whole artery, down to its smallest branches. {n}So there is rarely a target for a stent or a graft.",
   svg,
   [to("#plq", "a", attr={"d": "M250 118 C300 118 330 118 380 118 C360 200 290 215 250 118 Z"}, dur=1.2, note="Atherosclerosis: a focal, eccentric plaque."), show("#l-plq", at=0.8),
    to("#thT", "c", attr={"height": 62}, dur=2.2, ease="power1.inOut", note="CAV: immune-driven, concentric intimal thickening."),
    to("#thB", attr={"height": 62, "y": 608}, dur=2.2, ease="power1.inOut"), show("#l-cav", at=1.4),
    show("#l-no", "n", note="Treatment: prevention, then retransplantation.")]),
 NUM("How common", "{n}About 30 percent at 5 years, and about half of recipients by 10 years. It is a leading cause of late death and of retransplantation.",
     "n", "30", unit="%", caption="of recipients have CAV at 5 years", sub="About 50 percent at 10 years"),
 P("A silent disease",
   "{a}The transplanted heart has no nerves, so there is no angina. {b}It shows as heart failure, arrhythmia or sudden death, and is looked for with routine angiography. {c}Statins slow it.",
   [I("a", "Denervated heart: **no angina**", icon="alert", tone="bad"), I("b", "Found by **surveillance angiography**"), I("c", "**Statins** from the start slow it", icon="check", tone="good")]),
 R("Take home. {a}Diffuse and concentric, not focal. {answer}Allograft vasculopathy: about 30 percent at 5 years.",
   [("a", "CAV is **diffuse and concentric**, so it cannot be bypassed")],
   "C · **30 percent**"),
])
