"""Both atria seen from behind, as a map for the lesions of a Cox-maze operation (a diagram, not anatomy)."""
from atlas import tube, vol, PAL

VB_MZ = "0 0 1000 900"
MZ = dict(la="M400 200 C560 200 660 300 660 440 C660 590 560 690 400 690 C240 690 140 590 140 440 C140 300 240 200 400 200 Z",
          ra="M770 250 C860 250 920 340 920 470 C920 600 860 700 770 700 C690 700 640 610 640 470 C640 340 690 250 770 250 Z",
          laa="M190 290 C150 240 110 200 80 210 C50 222 60 280 100 310 C130 330 160 330 186 322 Z",
          raa="M850 300 C890 250 930 220 958 236 C984 254 968 310 930 334 C904 350 880 348 860 338 Z",
          box="M250 300 L550 300 C566 300 580 314 580 330 L580 560 C580 576 566 590 550 590 L250 590 C234 590 220 576 220 560 L220 330 C220 314 234 300 250 300 Z",
          mi="M440 590 L468 722", laal="M224 318 L150 282", cava="M770 200 L770 770", tv="M770 540 C810 580 850 630 884 688", raal="M790 330 C830 316 870 300 920 280")
MZP = dict(la=(400, 440), ra=(790, 470), svc=(770, 120), ivc=(770, 820), sn=(838, 268), laa=(100, 262), raa=(930, 284), mitral=(400, 746), tricuspid=(912, 664),
           pv=((300, 370), (300, 520), (500, 370), (500, 520)), box=(400, 300), cava=(770, 420))
LES = "#4A2F7A"

def maze(la=True, ra=True):
    """The left atrium #mz-la (its back wall with the four pulmonary vein openings #mz-pv, its appendage #mz-laa on the picture's left, the mitral
    annulus #mz-mitral below) and the right atrium #mz-ra (superior vena cava #mz-svc above, inferior #mz-ivc below, its appendage #mz-raa, the
    tricuspid annulus #mz-tric), with the sinus node #mz-sn at the junction of the superior vena cava and the atrium and its artery #mz-sna.
    #mz-sn-ring: a ring round the node, hidden (make it beat: loop it with scale and opacity).
    Lesions, each ONE path (draw it with drw): la=True: #mz-box (round all four pulmonary veins) #mz-mi (to the mitral annulus) #mz-laal (to the left
    appendage); ra=True: #mz-cava (from one vena cava to the other) #mz-tv (to the tricuspid annulus) #mz-raal (to the right appendage).
    Points: MZP. viewBox VB_MZ."""
    les = lambda i, d: f'<path id="mz-{i}" d="{d}" fill="none" stroke="{LES}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>'
    ann = lambda i, d: f'<g id="mz-{i}"><path d="{d}" fill="none" stroke="#8C7A52" stroke-width="18" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#EDE1C6" stroke-width="11" stroke-linecap="round"/></g>'
    o = tube("M770 30 L770 262", 64, "ven", "mz-svc") + tube("M770 690 L770 880", 68, "ven", "mz-ivc")
    o += vol(MZ["raa"], "ven", "mz-raa", sw=3.5) + vol(MZ["ra"], "ven", "mz-ra", sw=3.5) + vol(MZ["laa"], "atr", "mz-laa", sw=3.5) + vol(MZ["la"], "atr", "mz-la", sw=3.5)
    o += '<g id="mz-pv">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="36" ry="30" fill="#8C2B21" stroke="#D9584A" stroke-width="9"/>' for x, y in MZP["pv"]) + '</g>'
    o += ann("mitral", "M270 716 C340 764 460 764 530 716") + ann("tric", "M812 722 C866 716 918 676 940 612")
    o += '<path id="mz-sna" d="M972 170 C930 196 886 226 850 258" fill="none" stroke="#C0392B" stroke-width="6" stroke-linecap="round"/>'
    o += '<circle id="mz-sn-ring" cx="838" cy="268" r="34" fill="none" stroke="#C9951C" stroke-width="7" opacity="0"/>'
    o += '<ellipse id="mz-sn" cx="838" cy="268" rx="27" ry="15" transform="rotate(38 838 268)" fill="#F2C94C" stroke="#8A6D12" stroke-width="4"/>'
    if la: o += les("box", MZ["box"]) + les("mi", MZ["mi"]) + les("laal", MZ["laal"])
    if ra: o += les("cava", MZ["cava"]) + les("tv", MZ["tv"]) + les("raal", MZ["raal"])
    return o

SHEET = [("maze()", lambda: maze(), VB_MZ), ("left only", lambda: maze(ra=False), VB_MZ)]
