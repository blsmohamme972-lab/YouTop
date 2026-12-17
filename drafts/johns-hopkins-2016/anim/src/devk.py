"""devk: devices that support the circulation, for the plate look: the intra-aortic balloon pump, veno-arterial ECMO."""
from atlas import *
from atlas import _id

IABP = dict(down="M640 410 C648 425 648 675 640 690 C632 675 632 425 640 410 Z", up="M640 410 C669 425 669 675 640 690 C611 675 611 425 640 410 Z")
def _fp(i, d): return f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'

def _trunk(cath=False, ivc=False):
    o = ""
    if ivc: o += '<g id="ec-ivc">' + tube("M326 690 L326 850 C326 920 306 960 300 1012", 40, "ven") + '</g>'
    o += tube("M470 262 L456 150", 24, "art") + tube("M530 244 L530 130", 24, "art") + '<g id="ia-lsc">' + tube("M590 262 L612 150", 24, "art") + '</g>'
    o += '<g id="ia-ren">' + tube("M640 730 L556 756", 18, "art") + tube("M640 730 L724 756", 18, "art") + '</g>'
    o += tube("M640 812 C632 870 606 910 580 1000", 34, "art") + tube("M640 812 C648 870 674 910 700 1012", 34, "art")
    o += '<g id="ia-ao">' + tube("M400 480 C392 380 420 280 500 250 C590 220 640 290 640 380 L640 824", 62, "art") + '</g>'
    if cath:
        o += '<path id="ia-cath" d="M700 1000 C676 912 650 872 640 814 L640 396" fill="none" stroke="#4E545B" stroke-width="4" stroke-linecap="round"/>'
        o += f'<path id="ia-bal" d="{IABP["down"]}" fill="#EEF2FB" stroke="#5563B8" stroke-width="3"/>'
    o += vol("M330 470 C262 500 238 600 292 690 C340 760 450 760 492 680 C524 612 506 520 452 474 C420 452 370 452 330 470 Z", "mus", "ia-heart")
    return o + '<g id="ia-cor">' + artery("M414 490 C444 524 472 584 468 652", 8) + artery("M380 486 C340 520 300 590 306 660", 8) + '</g>'

def iabp():
    """The intra-aortic balloon pump: the aorta from the valve to the groins with a small heart, seen from the front (the patient's
    left on the picture's right). viewBox "190 100 600 920". Ids: #ia-ao (aorta) #ia-heart #ia-cor (two coronary arteries) #ia-bal
    (the balloon, one path: IABP["up"] inflated, IABP["down"] deflated; balloon(cue, until) makes it pump) #ia-cath (its catheter,
    from the femoral artery) #ia-lsc (left subclavian artery) #ia-ren (renal arteries).
    Flow paths: #f-ia-up (from the balloon back up the aorta to the root: diastole) #f-ia-cor1 #f-ia-cor2 (down the coronary arteries)
    #f-ia-out (out of the heart, round the arch and down: systole) #f-ia-legs (from the balloon downwards)."""
    return (_trunk(cath=True) + _fp("f-ia-up", "M640 400 L640 380 C640 290 590 226 500 250 C424 276 394 380 400 470") + _fp("f-ia-cor1", "M414 490 C444 524 472 584 468 652")
            + _fp("f-ia-cor2", "M380 486 C340 520 300 590 306 660") + _fp("f-ia-out", "M400 470 C394 380 424 276 500 250 C590 226 640 290 640 380 L640 820") + _fp("f-ia-legs", "M640 700 L640 820"))

def ecmo():
    """Veno-arterial ECMO through the groin: the same trunk as iabp() with the inferior vena cava, and the circuit under it.
    viewBox "190 100 640 1120". Ids: #ia-ao #ia-heart #ia-cor (as iabp) #ec-ivc (vena cava and right femoral vein) #ec-drain (the
    drainage cannula, its tip in the right atrium) #ec-in (tubing to the pump) #ec-pump (its rotor #ec-rotor turns:
    to("#ec-rotor", rotation=360, transformOrigin="50% 50%", repeat=30, dur=.8, ease="none")) #ec-oxy (the oxygenator) #ec-out
    (tubing to the artery) #ec-ret (the return cannula in the left femoral artery).
    Flow paths: #f-ec-drain (right atrium, down the cannula, to the pump: blue) #f-ec-ox (pump to oxygenator) #f-ec-ret (oxygenator,
    femoral artery, up the aorta to the arch: red) #f-ec-nat (what the heart itself ejects, down the aorta to meet it)."""
    ve, ar, st = PAL["ven"], PAL["art"], PAL["steel"]
    o = _trunk(ivc=True)
    o += f'<g id="ec-drain"><path d="M300 1012 C306 960 326 920 326 850 L328 660" fill="none" stroke="{ve[3]}" stroke-width="13" stroke-linecap="round"/><path d="M300 1012 C306 960 326 920 326 850 L328 660" fill="none" stroke="{ve[0]}" stroke-width="6" stroke-linecap="round"/></g>'
    o += '<g id="ec-in">' + tube("M300 1010 L300 1076 C300 1110 322 1110 350 1110 L380 1110", 18, "ven") + '</g>'
    o += '<g id="ec-mid">' + tube("M462 1110 L542 1110", 18, "ven") + '</g>'
    o += '<g id="ec-out">' + tube("M658 1110 L676 1110 C700 1110 700 1090 700 1066 L700 1010", 18, "art") + '</g>'
    o += f'<g id="ec-ret"><path d="M700 1012 C690 960 676 930 664 900" fill="none" stroke="{ar[3]}" stroke-width="13" stroke-linecap="round"/><path d="M700 1012 C690 960 676 930 664 900" fill="none" stroke="{ar[0]}" stroke-width="6" stroke-linecap="round"/></g>'
    bl = "".join(f'<path d="M0 0 C10 -14 26 -18 34 -8" fill="none" stroke="{st[4]}" stroke-width="7" stroke-linecap="round" transform="rotate({a})"/>' for a in (0, 90, 180, 270))
    o += (f'<g id="ec-pump"><circle cx="420" cy="1110" r="46" fill="{st[0]}" stroke="{st[4]}" stroke-width="4"/><circle cx="420" cy="1110" r="37" fill="{PAL["ven"][0]}" stroke="{st[3]}" stroke-width="2"/>'
          f'<g transform="translate(420 1110)"><g id="ec-rotor">{bl}<circle r="8" fill="{st[4]}"/></g></g></g>')
    hat = "".join(f'<path d="M{556 + 11 * i} 1070 L{556 + 11 * i} 1150" stroke="{ar[1] if i > 4 else ve[1]}" stroke-width="4" stroke-linecap="round"/>' for i in range(9))
    o += f'<g id="ec-oxy"><rect x="540" y="1056" width="120" height="108" rx="16" fill="#F4F1EA" stroke="{st[4]}" stroke-width="4"/>{hat}</g>'
    return (o + _fp("f-ec-drain", "M328 670 L326 850 C326 920 306 960 300 1012 L300 1076 C300 1110 322 1110 350 1110 L376 1110") + _fp("f-ec-ox", "M464 1110 L542 1110")
            + _fp("f-ec-ret", "M660 1110 L676 1110 C700 1110 700 1090 700 1012 C676 912 650 872 640 814 L640 380 C640 290 590 226 500 250")
            + _fp("f-ec-nat", "M400 470 C394 380 424 276 500 250 C590 226 640 290 640 380 L640 560"))

def balloon(cue=None, until=None, dur=.42):
    """The step that makes the balloon of iabp() pump (inflate and deflate) from a cue until another, or to the scene's end."""
    from sb import loop
    return loop("#ia-bal", cue, attr={"d": IABP["up"]}, dur=dur, **({"until": until} if until else {}))

SHEET = [("ecmo()", lambda: ecmo(), "190 100 640 1120"), ("iabp()", lambda: iabp(), "190 100 600 920"), ("iabp, inflated", lambda: iabp().replace(IABP["down"], IABP["up"]), "190 100 600 920")]
