from sb import *
from atlas import *
from propk import *
import cabgk as k

CP = [(120, 300), (230, 450), (330, 310), (440, 456), (540, 300), (610, 440), (690, 340), (150, 462)]
TG = [(384, 340), (452, 326), (506, 368), (482, 428), (416, 426), (364, 392), (438, 378), (340, 440)]
cell = lambda i, x, y: f'<g id="c{i}"><ellipse cx="{x}" cy="{y}" rx="36" ry="31" fill="#C0392B" stroke="#8C2B21" stroke-width="3"/><ellipse cx="{x}" cy="{y}" rx="16" ry="12" fill="#9E2B20" opacity=".75"/></g>'
ab = lambda x, y, r=0: f'<path transform="translate({x} {y}) rotate({r})" d="M0 15 L0 -2 M0 -2 L-11 -17 M0 -2 L11 -17" fill="none" stroke="#3F4D94" stroke-width="6.5" stroke-linecap="round"/>'
vessel = ('<rect x="40" y="230" width="720" height="300" fill="#F7DAD3"/><path d="M40 230 L760 230 M40 530 L760 530" stroke="#D9584A" stroke-width="16" stroke-linecap="butt"/>'
          '<rect id="isch" x="540" y="238" width="220" height="284" fill="#5B5A8E" opacity="0"/><path id="f-v" d="M40 380 L760 380" fill="none" stroke="none"/>')
free = '<g id="abf">' + "".join(ab(x, y, r) for x, y, r in ((180, 380, 20), (290, 270, -30), (390, 492, 160), (500, 400, 40), (580, 276, -10), (660, 486, 200), (86, 390, 90))) + '</g>'
bound = '<g id="abb">' + "".join(ab(x, y, r) for x, y, r in ((418, 344, 90), (480, 348, -40), (496, 404, 10), (448, 410, 200), (392, 380, -70), (352, 416, 130), (430, 462, 0))) + '</g>'
TY, TH = 200, 360
therm = lambda f, col: gauge("th", 860, TY, 50, TH, col, "", f) + txt(885, 122, "blood") + txt(885, 160, "temperature")
d1 = SVG("0 0 1000 720", vessel + free + "".join(cell(i, x, y) for i, (x, y) in enumerate(CP)) + bound + therm(.85, "#D63C20") + txt(885, 622, "37 °C", ident="t37") + txt(885, 622, "cooled", ident="tcold"))
LAD, RCA = k.COR["lad"], k.COR["rca"]
clump = lambda i, d, f: "".join(f'<circle cx="{k.at(d, g)[0]:.0f}" cy="{k.at(d, g)[1]:.0f}" r="9" fill="#7A1F16" stroke="#3D0F0B" stroke-width="2.5"/>' for g in (f, f + .05))
d2 = SVG("0 0 1000 1010", k.heart_front() + k.ischemia("lad", .5) + k.ischemia("rca", .55) + f'<g id="clumps">{clump(0, LAD, .5)}{clump(1, RCA, .55)}{clump(2, k.COR["cx"], .5)}</g>'
         + k.flowp("f-lad", LAD) + k.flowp("f-rca", RCA) + k.flowp("f-cx", k.COR["cx"]) + txt(500, 988, "cold cardioplegia", cls="big", ident="t-c") + txt(500, 988, "warm cardioplegia", cls="big", ident="t-w"))
cold = lambda u: [flow(f"#f-{n}", color="#7F92D6", r=5, count=3, dur=2.2, until=u) for n in ("lad", "rca", "cx")]
warm = lambda c: [flow(f"#f-{n}", c, color="#E8743B", r=5, count=3, dur=2.2) for n in ("lad", "rca", "cx")]

save(69, "Cold agglutinin disease in heart surgery", "69", [
 Q("The question. A woman having mitral repair has cold agglutinin disease. The most appropriate cardioplegia and temperature management?",
   "Elective mitral repair. Work-up of a haemolytic anaemia showed **cold agglutinin disease**.", ask="The most appropriate cardioplegia and temperature management?"),
 A("The answer is {reveal}D. {state}Warm cardioplegia and systemic normothermia.",
   ["Cold cardioplegia and mild systemic hypothermia", "Cold cardioplegia and systemic normothermia", "Warm cardioplegia and mild systemic hypothermia", "Warm cardioplegia and systemic normothermia"], 3,
   "**Warm cardioplegia** and **systemic normothermia**."),
 DIV,
 D("Antibodies that wake in the cold",
   "{a}Cold agglutinins are antibodies that lie idle at body temperature. {c}When the blood is cooled below their thermal range, they bind red cells and clump them. {h}The clumps plug small vessels, and the cells break down.",
   d1,
   [flow("#f-v", color="#F2A99E", r=5, count=5, dur=3.2, until="c"), pulse("#abf", "a", times=2, note="At 37 degrees the antibodies lie idle."),
    to("#thf", "c", attr=gset(TY, TH, .3), fill="#5B6EBA", dur=1.6), hide("#t37", "c"), show("#tcold", "c", at=.3),
    *[to(f"#c{i}", "c", x=TG[i][0] - CP[i][0], y=TG[i][1] - CP[i][1], dur=1.8, at=.8) for i in range(8)], to("#abf", "c", opacity=0, dur=.8, at=.8), to("#abb", "c", opacity=1, dur=.8, at=2.0, note="Cooled: they bind red cells into clumps."),
    to("#isch", "h", opacity=.4, dur=1.2, note="Clumps plug small vessels; cells break.")],
   hidden=["#abb"]),
 D("So nothing is cooled",
   "{k}Cold cardioplegia would chill the blood in the coronary arteries: clumps there mean poor protection and infarction. {w}So the heart is arrested warm, and the body is kept at normal temperature.",
   d2,
   [*cold("k"), show("#clumps", "k", at=1.0), show("#isc-lad", "k", at=1.6), show("#isc-rca", "k", at=1.6, note="Cold cardioplegia: clumps in the coronaries."),
    hide("#t-c", "w"), show("#t-w", "w", at=.2), hide("#clumps, #isc-lad, #isc-rca", "w", at=.4), *warm("w"), note("Warm heart, warm body: no clumping.", "w")]),
 WN("{a}Cold cardioplegia with cooling triggers the antibodies twice. {b}Cold cardioplegia alone still clumps cells in the coronaries. {c}Warm cardioplegia with a cooled body still chills the blood.",
    [W("a", 0, "Triggers the antibodies **twice**."), W("b", 1, "Clumps in the **coronaries**."), W("c", 2, "A cooled body still **chills the blood**.")]),
 R("Take home. {a}Cold agglutinins act only in the cold. {b}Keep the heart and the body warm. {answer}Warm cardioplegia and normothermia.",
   [("a", "Cold agglutinins act **only in the cold**"), ("b", "Keep the **heart and the body** warm")],
   "**Warm cardioplegia, normothermia**"),
])
