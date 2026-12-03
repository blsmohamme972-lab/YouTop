from sb import *

ribs = "".join(f'<path class="ln-neutral" stroke-width="14" opacity=".75" d="M402 {y} C360 {y - 6} 320 {y + 4} 280 {y + 22} M498 {y} C540 {y - 6} 580 {y + 4} 620 {y + 22}"/>' for y in (170, 250, 330, 410, 490, 570))
INC = [("i1", "M450 125 L450 350 Q450 384 385 394", "J upper"), ("i2", "M450 125 L450 372 M385 372 L515 372", "inverted T"),
       ("i3", "M450 340 L450 640", "lower half"), ("i4", "M372 215 L372 400", "parasternal")]
incs = "".join(f'<path id="{i}" class="ln-accent" stroke-width="9" stroke-linecap="round" fill="none" d="{d}"/>' for i, d, _ in INC)
names = "".join(f'<text id="t{k + 1}" x="670" y="{210 + 64 * k}">{n}</text>' for k, (_, _, n) in enumerate(INC))
svg = SVG("0 0 900 940", f"""
  <ellipse class="muscle" cx="470" cy="570" rx="150" ry="118"/>
  <ellipse id="ra" class="blue" cx="352" cy="505" rx="60" ry="84"/>
  <path id="ao" class="artery" style="stroke-width:62" d="M440 480 C440 390 430 310 500 258"/>
  <path class="panel" opacity=".72" d="M395 110 L505 110 L498 200 L490 640 Q450 680 410 640 L402 200 Z"/>
  {ribs}{incs}
  <text class="mono" x="670" y="150">INCISIONS</text>{names}
  <path id="ca" class="ln-neutral" style="stroke:#5C6068" stroke-width="13" stroke-linecap="round" d="M600 130 L506 262"/>
  <path id="cv" class="ln-neutral" style="stroke:#5C6068" stroke-width="13" stroke-linecap="round" d="M190 640 L336 516"/>
  <g id="l-ca"><text class="s" x="560" y="100">aortic cannula</text></g>
  <g id="l-cv"><text class="s" x="60" y="690">venous cannula:</text><text class="s" x="60" y="722">right atrium</text></g>
  <text id="l-dir" class="good big" x="450" y="820" text-anchor="middle">Central cannulation through each</text>
  <text id="l-fem" class="s" x="450" y="880" text-anchor="middle">femoral cannulation: an option, never a requirement</text>
""")
def cut(k, cue):
    st = [to(f"#i{k - 1}", cue, opacity=0.22, dur=0.3)] if k > 1 else []
    return st + [drw(f"#i{k}", None if st else cue, dur=0.8), show(f"#t{k}", at=0.3)]

save(267, "Minimally invasive aortic valve surgery", "54.2", [
 Q("The question. Peripheral cannulation is required for which of these incisions for minimally invasive aortic valve surgery?",
   "**Peripheral cannulation is required** for which incision for minimally invasive aortic valve surgery?"),
 A("The correct answer is {reveal}E. {state}Peripheral cannulation is not required for any of these incisions.",
   ['"J" partial upper sternotomy', "Midline lower half sternotomy", 'Inverted "T" upper half sternotomy', "Parasternal incision", "Peripheral cannulation is not required for any of these incisions"], 4,
   "**None** of these incisions requires peripheral cannulation."),
 DIV,
 D("Four small doors, one view",
   "{j}A J shaped upper sternotomy. {t}An inverted T. {l}A lower half sternotomy. {p}A right parasternal incision. {c}Each one opens straight onto the ascending aorta and the right atrium, so both cannulas go in centrally. {f}The femoral vessels remain an option when exposure is poor.",
   svg,
   cut(1, "j") + cut(2, "t") + cut(3, "l") + cut(4, "p")
   + [to("#i4", "c", opacity=0.22, dur=0.3), drw("#ca", dur=0.7, note="Aortic cannula in the ascending aorta, venous cannula in the right atrium."), drw("#cv", at=0.4, dur=0.7),
      show("#l-ca", at=0.6), show("#l-cv", at=0.9), pulse("#ao", at=1.0, times=1, scale=1.04), pulse("#ra", at=1.2, times=1, scale=1.06), show("#l-dir", at=1.6),
      show("#l-fem", "f", note="Peripheral cannulation: for poor exposure.")]),
 P("When the groin is used",
   "{a}Femoral cannulation is chosen when the exposure is poor. {b}It is used more often with a right anterior mini-thoracotomy. {c}It adds its own risks: retrograde flow, and injury to the femoral vessels.",
   [I("a", "**Poor exposure**: go peripheral"), I("b", "More often with a **right mini-thoracotomy**"), I("c", "Risks: **retrograde flow**, vessel injury", icon="alert", tone="bad")]),
 R("Take home. {a}A partial sternotomy still shows the aorta and the right atrium. {answer}Peripheral cannulation is not required for any of these incisions.",
   [("a", "Aorta and right atrium are **cannulated directly**")],
   "E · **Not required for any of them**"),
])
