from sb import *
from atlas import *
from propk import *
from rightk import *

small, big = plume_d((338, 562), (326, 520), (306, 468), 13), plume_d((338, 562), (324, 500), (282, 404), 28)
jet = lambda d: '<path id="tr" d="%s" fill="#4C5FB8" opacity=".8"/>' % d
leak = SVG(VB_R, heart() + jet(small) + lab("l-tv", 112, 812, ["tricuspid", "valve"], RP["tv"]))
badge = lambda n, x, y: f'<g id="n{n}"><circle cx="{x}" cy="{y}" r="27" fill="#FBFAF5" stroke="#2F6FA8" stroke-width="4.5"/><text class="big" x="{x}" y="{y + 15}" text-anchor="middle">{n}</text></g>'
echo = SVG("100 40 820 960", heart() + jet(big) + echo_fan() + badge(1, 278, 420) + badge(2, 222, 560) + badge(3, 400, 700) + badge(4, 528, 306) + badge(5, 650, 500))

save(119, "Tricuspid regurgitation years after mitral repair", "119", [
 Q("The question. Fifteen years after a mitral repair, a man who had mild tricuspid regurgitation now tires on hills. The best next test to evaluate his tricuspid valve?",
   "Mitral repair **15 years ago**; tricuspid regurgitation was **mild** then. Now **fatigue on exertion**.", ask="The best next diagnostic test for his tricuspid valve?"),
 A("The answer is {reveal}D. {state}A transthoracic echocardiogram.",
   ["Cardiac MRI", "Cardiopulmonary exercise testing", "Right heart catheterization", "Transthoracic echocardiogram"], 3,
   "**A transthoracic echocardiogram**."),
 DIV,
 D("A leak that grew",
   "{m}At the first operation the tricuspid leak was mild, and was left. {g}Over the years the annulus can stretch, and the leak grows. {f}Fatigue is its symptom.",
   leak,
   [loop("#tr", opacity=.12, dur=.45), note("15 years ago: mild regurgitation, left alone.", "m"),
    to("#tr", "g", attr={"d": big}, dur=2.4, note="The annulus stretches: the leak grows."),
    note("Fatigue on exertion is its symptom.", "f")]),
 D("One test, five answers",
   "{e}One echo answers almost everything. {a}How severe the leak is, and why. {b}The size of the annulus. {c}The size and function of the right ventricle. {d}The pulmonary pressure. {r}And it checks the repaired mitral valve.",
   echo,
   [loop("#tr", opacity=.12, dur=.45), show("#fan", "e", note="One echo answers almost everything."),
    to("#fan-ray", "e", rotation=-26, svgOrigin="572 912", dur=.01), to("#fan-ray", "e", at=.05, rotation=26, svgOrigin="572 912", dur=1.4, repeat=15, yoyo=True),
    show("#n1", "a", note="1. How severe the leak is, and why."), show("#n2", "b", note="2. The size of the annulus."),
    show("#n3", "c", note="3. The right ventricle: size and function."), show("#n4", "d", note="4. The pulmonary pressure."),
    show("#n5", "r", note="5. The repaired mitral valve.")]),
 WN("{a}MRI, {b}exercise testing {c}and right heart catheterisation are second-line tests, for questions the echo leaves open.",
    [W("a", 0, "**Second line**, after the echo."), W("b", 1, "**Second line**, after the echo."), W("c", 2, "**Second line**, after the echo.")]),
 R("Take home. {a}New symptoms after valve surgery: start with an echo. {b}It grades the leak and measures the right heart. {answer}A transthoracic echocardiogram.",
   [("a", "New symptoms after valve surgery: **echo first**"), ("b", "Severity, mechanism, annulus, **right ventricle**, pressure")],
   "**Transthoracic echocardiogram**"),
])
