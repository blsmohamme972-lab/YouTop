from sb import *
from parts import *

svg = SVG("120 30 660 830", f"""
  {lv_long()}
  <path id="jet" fill="none" stroke="none" d="M450 396 L450 150"/>
  <text class="mono" x="450" y="200" text-anchor="middle">LEFT ATRIUM</text>
  <g id="l-n"><text class="good" x="450" y="520" text-anchor="middle">elliptical</text></g>
  <g id="l-s"><text class="bad" x="450" y="520" text-anchor="middle">spherical</text></g>
  <g id="l-t"><circle class="dot" cx="398" cy="404" r="6"/><path class="lead" d="M398 404 L300 470"/><text class="s" x="230" y="500">leaflets</text><text class="s" x="230" y="532">tethered</text></g>
  <text id="l-mr" class="bad" x="450" y="250" text-anchor="middle">mitral regurgitation</text>
""")

save(256, "Ischaemic cardiomyopathy", "52.1", [
 Q("The question. Which statement is true of the ventricular remodelling caused by ischaemic cardiomyopathy?",
   "Which is true regarding the pathophysiology of **ICM-induced ventricular remodeling**?"),
 A("The correct answer is {reveal}B. {state}Mitral insufficiency that develops as the ventricle dilates makes global systolic function worse.",
   ["There is an increase in the end-systolic diameter and volume of the LV", "Concomitant mitral insufficiency worsens global systolic function",
    "Progressive dilation of the LV eventually leads to aortic insufficiency", "The ventricle becomes more elliptical shaped", "Wall stress is decreased as the ventricle thins and dilates"], 1,
   "**Mitral insufficiency** from remodelling **worsens global systolic function**."),
 DIV,
 D("A ventricle that loses its shape",
   "{n}A healthy left ventricle is an ellipse, and its mitral leaflets meet. {d}After infarction it dilates, thins, and turns into a sphere. {t}The papillary muscles move apart and pull the leaflets down, {mr}so the valve leaks. {loop}The leak adds volume, the ventricle dilates more, and forward output falls.",
   svg,
   [show("#l-n", "n", note="Normal: an ellipse, leaflets closing on the annular plane.")]
   + [hide("#l-n", "d", dur=0.3)] + lv_morph(to, LVD, 2.0, note="Remodelling: dilated, thin-walled, spherical.") + [show("#l-s", at=1.6),
    show("#l-t", "t", note="Papillary muscles displaced: the leaflets are tethered and cannot meet."),
    flow("#jet", "mr", count=5, dur=0.8, color="#E8472A", r=10), show("#l-mr"), hide("#l-t", dur=0.3),
    pulse("#lw", "loop", times=2, scale=1.03, note="Regurgitation, volume load, more dilation: a vicious circle.")]),
 WN("{d}The ventricle becomes more spherical, not more elliptical. {e}By Laplace's law, a larger radius and a thinner wall raise wall stress. {c}And dilation makes the mitral valve leak, not the aortic.",
    [W("d", 3, "It becomes more **spherical**"), W("e", 4, "Wall stress **rises**: bigger radius, thinner wall"), W("c", 2, "Dilation causes **mitral**, not aortic, insufficiency")]),
 R("Take home. {a}Dilation tethers the mitral valve, and the leak feeds the dilation. {answer}Mitral insufficiency worsens global systolic function.",
   [("a", "Sphere, tethering, regurgitation: a **vicious circle**")],
   "B · Mitral insufficiency **worsens systolic function**"),
])
