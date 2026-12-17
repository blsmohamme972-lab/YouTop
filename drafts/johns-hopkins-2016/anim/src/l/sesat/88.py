from sb import *
from atlas import *
from propk import *
from lax import *

RED = "#D9584A"; ZX = 1120; vy = lambda v: 820 - (v - 2) * 200
bar = (f'<rect x="{ZX - 15}" y="{vy(5)}" width="30" height="{vy(4) - vy(5)}" fill="{BAD}"/><rect x="{ZX - 15}" y="{vy(4)}" width="30" height="{vy(3) - vy(4)}" fill="{AMB}"/><rect x="{ZX - 15}" y="{vy(3)}" width="30" height="{vy(2) - vy(3)}" fill="#B9BEC6"/>'
       + "".join(f'<path d="M{ZX - 26} {vy(v)} L{ZX + 26} {vy(v)}" stroke="{GREY}" stroke-width="5" stroke-linecap="round"/>' + txt(ZX + 44, vy(v) + 12, str(v), anchor="start") for v in (2, 3, 4, 5))
       + txt(ZX + 10, vy(5) - 84, "velocity") + txt(ZX + 10, vy(5) - 44, "m/s")
       + txt(ZX - 34, vy(4.5) + 12, "severe", anchor="end") + txt(ZX - 34, vy(3.5) + 12, "moderate", anchor="end") + txt(ZX - 34, vy(2.5) + 12, "mild", anchor="end")
       + f'<g id="vmark"><circle cx="{ZX}" cy="{vy(2)}" r="22" fill="{PAPER}" stroke="{INK}" stroke-width="8"/></g>')
d1 = SVG("150 20 1090 950", lax("open", "closed", "normal", calc=True, sysmv="closed") + lx_names() + bar)
X0, PY = 330, 122
def row(i, name, every, y, ts):
    o = txt(40, y - 8, name, anchor="start") + txt(40, y + 32, every, anchor="start") + f'<path d="M{X0} {y} L{X0 + 5 * PY} {y}" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
    return o + f'<g id="dots{i}">' + "".join(f'<circle cx="{X0 + t * PY:.0f}" cy="{y}" r="15" fill="{SKY}" stroke="{INK}" stroke-width="3"/>' for t in ts) + '</g>'
axis = "".join(f'<path d="M{X0 + t * PY} 636 L{X0 + t * PY} 656" stroke="{GREY}" stroke-width="5" stroke-linecap="round"/>' + txt(X0 + t * PY, 704, str(t)) for t in range(6)) + txt(40, 704, "years", anchor="start")
d2 = SVG("0 60 1000 680", '<rect id="band" x="24" y="312" width="952" height="112" rx="16" fill="#A9690A" fill-opacity=".14"/>'
         + row("A", "mild", "3 to 5 years", 190, (0, 4)) + row("B", "moderate", "1 to 2 years", 370, (0, 1.5, 3, 4.5)) + row("C", "severe", "6 to 12 months", 550, (0, .75, 1.5, 2.25, 3, 3.75, 4.5))
         + axis + f'<g id="tmark"><circle cx="{X0}" cy="370" r="26" fill="none" stroke="{BAD}" stroke-width="8"/></g>')

save(88, "Moderate aortic stenosis without symptoms", "88", [
 Q("The question. An asymptomatic man has aortic stenosis: peak velocity three point six, mean gradient thirty-four, valve area one point two. The best next step?",
   "Asymptomatic, age 68. **Vmax 3.6 m/s**, mean gradient **34 mmHg**, valve area **1.2 cm²**, EF 55%.", ask="The best next step?"),
 A("The answer is {reveal}D. {state}Repeat the echocardiogram in twelve to eighteen months.",
   ["Exercise stress echocardiogram", "Percutaneous valve replacement", "Pre-operative coronary angiography", "Repeat transthoracic echocardiogram in 12-18 months"], 3,
   "**Repeat the echo** in 12 to 18 months."),
 DIV,
 D("Three numbers, one grade",
   "{v}His peak jet velocity is three point six metres per second. {g}With a mean gradient of thirty-four {a}and an area of one point two, all three say moderate. {n}And he has no symptoms.",
   d1,
   [*lax_beat("closed", "stenosis", "normal", jet="as", dur=.5), flow("#f-lx-out", color=RED, r=6, count=2, dur=2.2),
    to("#vmark", "v", y=-320, dur=1.6, note="Peak velocity 3.6 m/s: moderate."),
    note("Mean gradient 34 mmHg: moderate (20 to 39).", "g"), note("Valve area 1.2 cm²: moderate (1.0 to 1.5).", "a"),
    note("No symptoms, EF 55%: nothing to fix yet.", "n")]),
 D("Watched on a timetable",
   "{m}Moderate stenosis is watched: an echo every one to two years. {s}His next is due in twelve to eighteen months. {v}Once severe, every six to twelve months. {r}Replacement waits for severe stenosis with symptoms, or a falling ejection fraction.",
   d2,
   [show("#band", "m"), show("#dotsA", "m"), show("#dotsB", "m", note="Moderate: an echo every 1 to 2 years."),
    to("#tmark", "s", x=1.5 * PY, dur=1.6, note="His next echo: 12 to 18 months."),
    show("#dotsC", "v", note="Severe: every 6 to 12 months."),
    note("Replace: severe with symptoms or low EF.", "r")]),
 WN("{a}An exercise test is for severe stenosis that seems silent. {c}Coronary angiography comes before a planned operation. {b}And nothing here calls for a valve yet.",
    [W("a", 0, "For **severe** stenosis without symptoms."), W("c", 2, "Only before a **planned operation**."), W("b", 1, "Moderate, no symptoms: **no valve yet**.")]),
 R("Take home. {a}Moderate stenosis without symptoms is watched: {b}an echo every one to two years. {answer}Repeat the echo in twelve to eighteen months.",
   [("a", "Moderate, asymptomatic: **watch**"), ("b", "Echo every **1 to 2 years**")],
   "**Repeat echo in 12 to 18 months**"),
])
