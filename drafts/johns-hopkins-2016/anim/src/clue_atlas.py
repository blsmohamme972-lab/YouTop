"""Anatomical details for the narrated question walkthroughs in SESATS 13."""
from flow_atlas import *

HONEY = "#FFDA66"
VEIN = "#37589C"
TEAL = "#0D8880"
ROSE = "#943D4A"


def focus(name, x, y, rx, ry=None):
    return group(name, disk(x, y, rx, "none", INK, 12, ry=ry)
                 + disk(x, y, rx, "none", HONEY, 7, ry=ry))


def thread(path, name=""):
    return group(name, stroke(path, "#784430", 23) + stroke(path, HONEY, 15)
                 + stroke(path, "#A46630", 8, extra='stroke-dasharray="3 16"'))


def ventricle(x, y, k=1, left=True, name=""):
    # Centre of chamber at x,y. The apical end points down and medially.
    d = ("M-154 -97 C-130 -236 97 -223 143 -109 C198 11 87 208 -8 218 "
         "C-113 185 -178 43 -154 -97 Z")
    c = ("M-109 -91 C-95 -175 80 -179 104 -83 C138 44 22 117 2 163 "
         "C-43 118 -126 19 -109 -91 Z")
    fill = paint("redpool" if left else "bluepool")
    g = vol(d) + area(c, fill, ROSE if left else VEIN, 4)
    g += gloss("M-132 -66 Q-125 -162 -40 -168", 10, .58)
    for s in (-1, 1):
        for i in range(3):
            px = s*(68-i*14)
            py = 20+i*28
            g += stroke(f"M{px} {py} l{-s*20} 17 l{-s*2} 24", "#834346", 6, extra='opacity=".4"')
    return group(name, group("", g, f'transform="translate({x} {y}) scale({k if left else -k} {k})"'))


def leaflet(path, name):
    return group(name, stroke(path, "#6A4138", 19) + stroke(path, "#FFEDC0", 13))


def branch(x, y, m=1):
    """Aortic arch, with the proximal ascending limb at the given point."""
    g = tube("M0 0 V-87 C0 -234 193 -240 193 -95 L193 45", 98, "art")
    for x0, y0, dx in [(29,-143,-19),(83,-186,-2),(137,-163,21)]:
        g += tube(f"M{x0} {y0} L{x0+dx} -266", 36, "art") + cut(x0+dx,-266,36,90)
    g += cut(193,45,98,90)
    return group("", g, f'transform="translate({x} {y}) scale({m})"')


def four_veins(y=440):
    """The four main pulmonary venous tributaries viewed from behind."""
    g=""
    for s,t in [(-1,-1),(1,-1),(-1,1),(1,1)]:
        start=450+s*381
        sy=y+t*160
        side=("l" if s<0 else "r")+("up" if t<0 else "down")
        d=f"M{start} {sy} Q{450+s*265} {sy} {450+s*161} {y+t*67} L{450+s*80} {y+t*33}"
        g+=tube(d,78,"art")+cut(start,sy,78,0,"art")+route(side,d)
    return g+disk(450,y,187,paint("pink"),ROSE,5,ry=139)


def tributaries(cue, until=None):
    opts={"until": until} if until else {}
    return [stream(i,cue,WHITE,2.1,5,10,**opts) for i in ("lup","rup","ldown","rdown")]


def atrial_pair(top, bottom):
    """Opened right/left atria. Septal tissue extends to top and resumes at bottom."""
    out = atria()
    out += area("M450 313 L450 623 Q202 709 116 508 C64 313 320 239 450 313 Z",
                paint("bluepool"), VEIN, 3)+ridges()
    out += disk(275,333,52,"#425A97","#96ACDE",4,ry=21)
    for d in (f"M450 295 V{top}",f"M450 {bottom} V643"):
        out += stroke(d,ROSE,34) + stroke(d,"#F9B69E",25) + gloss(d,6,.74)
    return out
