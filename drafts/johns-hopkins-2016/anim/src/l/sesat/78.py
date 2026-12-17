from sb import *
from atlas import *
from propk import *
from lvk import *
import ecgk

def wire(i, d, attrs=""):
    x, y = d.split()[-2:]
    return (f'<g id="{i}"{attrs}><path d="{d}" fill="none" stroke="#FBF9F4" stroke-width="14" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#565A61" stroke-width="7" stroke-linecap="round"/>'
            f'<circle cx="{x}" cy="{y}" r="15" fill="#2C2F34" stroke="#FBF9F4" stroke-width="3"/></g>')
E = dict(x=170, w=660, secs=3.6); YE, HE = 830, 140
BIV = ecgk.ecg("bivpace", y=YE + .62 * HE, **E)
names = txt(360, 440, "septum") + txt(640, 440, "lateral")
old = wire("leadA", "M410 30 C420 80 446 130 457 166") + wire("leadB", "M650 30 C630 80 596 140 579 174") + lab("l-a", 700, 62, ["her leads:", "anterior wall"], (602, 132))
VBX = "0 10 1000 980"
d1 = SVG(VBX, short_axis() + names + old + '<circle id="target" cx="801" cy="523" r="44" fill="none" stroke="#2E7D66" stroke-width="8" stroke-dasharray="14 9"/>'
         + ecgk.strip("lbbb", "e1", y=YE, h=HE, **E) + txt(846, 912, "165 ms", anchor="start"))
d2 = SVG(VBX, short_axis() + names + old + wire("leadN", "M962 276 C934 356 880 470 806 524", ' transform="translate(36 -40)" opacity="0"') + lab("l-n", 826, 640, ["new lead,", "lateral"])
         + ecgk.strip("lbbb", "e1", y=YE, h=HE, **E) + txt(846, 912, "165 ms", anchor="start", ident="t-w") + txt(846, 912, "narrower", anchor="start", ident="t-nw"))
def dys(until=None):
    return [*sa_beat(only=["antsep", "infsep"], dur=.45, until=until), *sa_beat(only=["ant", "inf"], dur=.45, until=until, at=.22), *sa_beat(only=["antlat", "inflat"], dur=.45, until=until, at=.45)]

save(78, "A resynchronisation lead in the wrong place", "78", [
 Q("The question. Ejection fraction twenty-five percent, left bundle branch block, QRS one sixty-five. Two epicardial pacing leads were placed, yet she stays in heart failure. The best next step?",
   "EF **25%**, **LBBB**, QRS **165 ms**. Two epicardial leads placed for resynchronisation; **heart failure persists**.", ask="The best next step?"),
 A("The answer is {reveal}B. {state}Place another epicardial lead, more laterally.",
   ["Increasing the amplitude on the existing left ventricular epicardial lead", "Placement of another more lateral epicardial lead", "Refer for heart transplant",
    "Switching the current lead for the second epicardial lead"], 1,
   "**Another epicardial lead**, placed more laterally."),
 DIV,
 D("The wall that contracts last",
   "{l}In left bundle branch block the septum contracts first, the lateral wall last. {b}The ventricle rocks instead of squeezing. {p}Resynchronisation paces that late wall. {a}Her lead sits on the anterior wall, too far forward.",
   d1,
   [*dys(), note("Septum first, the lateral wall last.", "l"), note("The ventricle rocks; it does not squeeze.", "b"),
    show("#target", "p", note="CRT works by pacing the late wall."), pulse("#target", "p", times=2, at=.3),
    pulse("#leadA, #leadB", "a", times=2, note="Her leads are anterior: too far forward.")]),
 D("A lead where the delay is",
   "{n}A new epicardial lead goes onto the lateral wall. {t}Paced there, both walls contract together, {q}and the wide QRS narrows. {c}With her bundle branch block and wide QRS, she should respond.",
   d2,
   [*dys("t"), to("#leadN", "n", opacity=1, dur=.3), to("#leadN", "n", x=0, y=0, dur=1.4, at=.2), show("#l-n", "n", at=1.2, note="A new lead on the late lateral wall."),
    *sa_beat(cue="t", dur=.45, at=.15), note("Both walls now contract together.", "t"),
    to("#e1", "q", attr={"d": BIV}, dur=.8), hide("#t-w", "q"), show("#t-nw", "q", note="The wide QRS narrows."),
    note("LBBB, QRS 165 ms: she should respond.", "c")]),
 WN("{a}More output from a badly placed lead does not move the point of stimulation. {d}The second existing lead is no more lateral. {c}Transplant comes only after resynchronisation has failed.",
    [W("a", 0, "Does **not move** the point of stimulation."), W("d", 3, "The second lead is **no more lateral**."), W("c", 2, "Only after resynchronisation has **failed**.")]),
 R("Take home. {a}In left bundle branch block the lateral wall is late. {b}The lead must sit there. {answer}Another, more lateral, epicardial lead.",
   [("a", "LBBB: the **lateral wall** contracts last"), ("b", "The lead must **sit there**")],
   "**A more lateral epicardial lead**"),
])
