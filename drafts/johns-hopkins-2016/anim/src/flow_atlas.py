"""Cutaways for SESATS 13. Coordinates are in the anterior view (patient's right at left).
Uses only the drawing operations shipped with YouTop 2.9.2.
"""
from html import escape
from math import sin, cos, radians
import re

from atlas import artery, cut, gloss, tube, vol
from sb import SVG, D, drw, flow, hide, show, to

INK = "#252F40"
SEA = "#086E68"
RED = "#B9323D"
BLUE = "#285199"
GOLD = "#AF6417"
PAPER = "#F3F0EA"
WHITE = "#FFFEF9"
PURPLE = "#76477D"


def tag(name):
    return f' id="{name}"' if name else ""


def group(name, body, extra=""):
    return f'<g{tag(name)} {extra}>{body}</g>'


def stroke(d, color=INK, w=4, name="", extra=""):
    return (f'<path{tag(name)} d="{d}" fill="none" stroke="{color}" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round" {extra}/>')


def area(d, color, rim="none", w=3, name="", extra=""):
    return (f'<path{tag(name)} d="{d}" fill="{color}" stroke="{rim}" stroke-width="{w}" '
            f'stroke-linejoin="round" {extra}/>')


def disk(x, y, rx, color, rim="none", w=3, name="", ry=None, extra=""):
    return (f'<ellipse{tag(name)} cx="{x}" cy="{y}" rx="{rx}" ry="{ry or rx}" '
            f'fill="{color}" stroke="{rim}" stroke-width="{w}" {extra}/>')


def text(x, y, value, color=INK, size=40, anchor="middle", weight=600, name=""):
    # A fine paper rim keeps outside labels crisp over the ends of leaders.
    rim = PAPER if color != WHITE else "transparent"
    return (f'<text{tag(name)} x="{x}" y="{y}" text-anchor="{anchor}" '
            f'style="font-size:{size}px;font-weight:{weight};fill:{color};'
            f'paint-order:stroke;stroke:{rim};stroke-width:6px;stroke-linejoin:round">'
            f'{escape(str(value))}</text>')


def label(name, x, y, words, point=None, color=INK, size=39, anchor="middle"):
    body = ""
    lines = words.split("|")
    if point:
        px, py = point
        top = py < y
        sy = y - size - 5 if top else y + (len(lines)-1)*(size+5) + 16
        bend = min(50, abs(sy-py) * .7) * (-1 if top else 1)
        d = f"M{x} {sy} v{bend:.1f} L{px} {py}"
        body += stroke(d, WHITE, 7) + stroke(d, color, 3) + disk(px, py, 8, color, WHITE, 3)
    body += "".join(text(x, y+i*(size+5), line, color, size, anchor) for i, line in enumerate(lines))
    return group(name, body)


def gradient(name, colors, radial=False, vertical=False):
    kind = "radialGradient" if radial else "linearGradient"
    pos = ('cx=".37" cy=".28" r=".8"' if radial else 'x2="0" y2="1"' if vertical else 'x2="1" y2="0"')
    stops = "".join(f'<stop offset="{i/(len(colors)-1):.3f}" stop-color="{v}"/>' for i,v in enumerate(colors))
    return f'<{kind} id="{name}" {pos}>{stops}</{kind}>'


def paint(name):
    return f"url(#{name})"


def shadow(x=450, y=805, w=310, h=34):
    return disk(x, y, w, paint("mist"), ry=h, extra='opacity=".24"')


def plate(scene, body, steps, vb="0 0 900 920", defs="", hidden=None):
    # Namespace local fills/clip paths. All scenes share the same WebView document.
    defs += gradient("pink", ["#FEB4A2", "#E68076", "#BA5357", "#7C303B"], True)
    defs += gradient("bluepool", ["#E2F6FC", "#B6D6F2", "#82A6D6", "#4963A1"], True)
    defs += gradient("redpool", ["#FFE8D9", "#FAC2AA", "#EB8A81", "#B34A59"], True)
    defs += gradient("mixed", ["#EFDAED", "#C79BC7", "#82558A"], True)
    defs += gradient("tissue", ["#FFFFEF", "#F9E7BB", "#DBAD72", "#AC7547"], True)
    defs += gradient("cuff", ["#798B93", "#FFFEF4", "#BCD4D8", "#57727B"])
    defs += ('<radialGradient id="mist"><stop stop-color="#35213C" stop-opacity=".69"/>'
             '<stop offset="1" stop-color="#35213C" stop-opacity="0"/></radialGradient>')
    doc = SVG(vb, "<defs>" + defs + "</defs>" + body)
    prefix = re.sub("[^a-zA-Z]", "", scene[0])[:12]
    for key in re.findall(r'<(?:linearGradient|radialGradient|clipPath|pattern) id="([^"]+)"', defs):
        doc = doc.replace(f'id="{key}"', f'id="{prefix}{key}"').replace(paint(key), paint(prefix+key))
    return D(*scene, doc, steps, hidden)


def route(name, path, color=INK, width=0, dashed=False):
    return stroke(path, color if width else "none", width, name,
                  'stroke-dasharray="8 13"' if dashed else '')


def stream(name, cue, color=WHITE, seconds=1.7, dots=6, r=10, **kw):
    return flow("#"+name, cue, dur=seconds, count=dots, r=r, color=color, **kw)


def shape(target, d, cue=None, dur=1, **kw):
    return to(target, cue, attr={"d": d}, dur=dur, **kw)


def move_label(old, new, cue, **kw):
    return [hide("#"+old, cue, dur=.22), show("#"+new, at=.27, **kw)]


def stitches(name, x0, y0, x1, y1, count=9, span=15):
    dx, dy = x1-x0, y1-y0
    length = (dx*dx+dy*dy)**.5
    x, y = -dy * span / length, dx * span / length
    out = ""
    for i in range(count):
        t = (i+.5) / count
        a, b = x0+dx*t, y0+dy*t
        d = f"M{a-x:.1f} {b-y:.1f} Q{a-4:.1f} {b-5:.1f} {a+x:.1f} {b+y:.1f}"
        out += stroke(d, "#16564F", 5) + disk(round(a-x,1), round(b-y,1), 3.7, "#083C40")
    return group(name, out)


def lung(x, y, scale=1, flip=False):
    """Costal contour, oblique fissure and a branching intrapulmonary tree."""
    d = ("M-8 -217 C51 -220 67 -138 52 -68 C32 -5 83 73 65 152 "
         "C50 194 -82 243 -133 202 C-176 160 -138 -34 -100 -122 Q-63 -209 -8 -217 Z")
    out = vol(d, "lung") + gloss("M-113 2 Q-88 -159 -27 -192",12,.45)
    out += stroke("M-137 109 Q-50 64 46 -40", "#995B5A", 4, extra='opacity=".66"')
    for d in ("M59 -35 Q7 25 -52 123 L-88 150","M22 12 Q-29 -7 -71 -86",
              "M-26 79 L-83 63","M-20 66 L0 140","M-43 -34 L-83 -23",
              "M-30 -19 L-23 -116","M-10 90 L-7 121 M-28 89 L-20 159"):
        out += stroke(d, "#9F5C59", 6, extra='opacity=".51"')
        out += stroke(d, "#FFEEE3", 3, extra='opacity=".88"')
    return group("", out, f'transform="translate({x} {y}) scale({-scale if flip else scale} {scale})"')


def finish(n, title, scenes):
    from sb import save
    # Leave a beat for the learner to predict the outcome before cutting away.
    for sc in scenes:
        if sc["type"] == "question":
            sc["pause"] = 1.35
        elif sc["type"] in ("draw", "figure"):
            sc["pause"] = .95
    save(n, title, str(n), scenes)


def atria():
    """Close-up of the atrial septum with both caval orifices. Septum added by the caller."""
    out = shadow(448,840,289,45)
    for x,y in [(837,240),(866,436)]:
        a = f"M{x} {y} Q{x-64} {y-4} 688 {y+95}"
        out += tube(a,66,"art") + cut(x,y,66,-6,"art")
    out += tube("M267 122 Q250 210 290 340",130,"ven")+cut(267,122,130,98,"ven")
    out += tube("M343 818 Q342 684 352 580",145,"ven")+cut(343,818,145,89,"ven")
    d=("M440 280 C308 209 111 272 78 388 C28 498 104 650 210 687 "
       "Q338 728 448 655 C595 722 811 639 827 471 C850 268 653 165 440 280 Z")
    out += area(d,paint("pink"),"#82343F",5)
    out += gloss("M113 370 C184 254 310 251 399 288 M489 281 Q656 209 757 325",14,.65)
    out += area("M451 311 C320 239 145 301 116 416 C93 545 204 716 450 623 "
                "C666 710 818 567 780 407 C750 275 606 225 451 311 Z",
                paint("redpool"),"#8E444A",5)
    for y in (338,430):
        out+=disk(711,y,38,"#F8A291","#AA534E",3,ry=26)
        out+=disk(714,y-4,30,"#8E3643",ry=20)
        out+=gloss(f"M683 {y+9} Q709 {y+32} 734 {y+12}",4,.8)
    out += disk(277,317,58,BLUE,ry=25)
    return out


def ridges():
    lines = ""
    for i in range(5):
        d=f"M{147+i*11} {376-i*10} q{-42+i*4} 98 {22+i*8} {174+i*19}"
        lines+=stroke(d,"#5F75A5",6)+gloss(d,3,.56)
    return group("",lines,'opacity=".52"')


def atrial_names():
    return (text(230,428,"RA",BLUE,48,weight=700) +
            text(615,418,"LA",RED,48,weight=700))


def airway(x1,y1,x2,y2,width=112,n=10):
    """Cartilage ridges with curved ends around the anterior wall."""
    length = ((x2-x1)**2+(y2-y1)**2)**.5
    dx,dy = (x2-x1)/length,(y2-y1)/length
    body = tube(f"M{x1} {y1} L{x2} {y2}", width, "bone")
    for i in range(n):
        dist = (i+.48) * length/n
        x,y=x1+dist*dx,y1+dist*dy
        a,b=dy*width*.45,-dx*width*.45
        d=f"M{x-a:.1f} {y-b:.1f} Q{x+9*dx:.1f} {y+9*dy:.1f} {x+a:.1f} {y+b:.1f}"
        body+=stroke(d,"#867F73",10)+stroke(d,"#F6F3D9",6)
    return body


def airway_section(cx,cy,r):
    """Airway seen in cross-section with mucosa inside the cartilage."""
    out = disk(cx,cy,r,paint("cuff"),"#785D4F",5)
    out += disk(cx,cy,r*.88,paint("pink"),"#A96855",4)
    out += disk(cx,cy,r*.73,"#4C2432","#F6967A",5)
    for i in range(49):
        a=radians(i*360/49)
        x,y=cos(a)*r,sin(a)*r
        out+=stroke(f"M{cx+x*.75:.1f} {cy+y*.75:.1f} l{x*.07:.1f} {y*.07:.1f}",
                    "#92382B",2.7,extra='opacity=".48"')
    out += disk(cx,cy,r*.59,"#261F2C",ry=r*.55)
    return out
