"""devk: devices that support the circulation, for the plate look. So far the intra-aortic balloon pump."""
from atlas import *
from atlas import _id

IABP = dict(down="M640 410 C648 425 648 675 640 690 C632 675 632 425 640 410 Z", up="M640 410 C669 425 669 675 640 690 C611 675 611 425 640 410 Z")
def _fp(i, d): return f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'

def iabp():
    """The intra-aortic balloon pump: the aorta from the valve to the groins with a small heart, seen from the front (the patient's
    left on the picture's right). viewBox "190 100 600 920". Ids: #ia-ao (aorta) #ia-heart #ia-cor (two coronary arteries) #ia-bal
    (the balloon, one path: IABP["up"] inflated, IABP["down"] deflated; balloon(cue, until) makes it pump) #ia-cath (its catheter,
    from the femoral artery) #ia-lsc (left subclavian artery) #ia-ren (renal arteries).
    Flow paths: #f-ia-up (from the balloon back up the aorta to the root: diastole) #f-ia-cor1 #f-ia-cor2 (down the coronary arteries)
    #f-ia-out (out of the heart, round the arch and down: systole) #f-ia-legs (from the balloon downwards)."""
    o = tube("M470 262 L456 150", 24, "art") + tube("M530 244 L530 130", 24, "art") + '<g id="ia-lsc">' + tube("M590 262 L612 150", 24, "art") + '</g>'
    o += '<g id="ia-ren">' + tube("M640 730 L556 756", 18, "art") + tube("M640 730 L724 756", 18, "art") + '</g>'
    o += tube("M640 812 C632 870 606 910 580 1000", 34, "art") + tube("M640 812 C648 870 674 910 700 1000", 34, "art")
    o += '<g id="ia-ao">' + tube("M400 480 C392 380 420 280 500 250 C590 220 640 290 640 380 L640 824", 62, "art") + '</g>'
    o += '<path id="ia-cath" d="M700 1000 C676 912 650 872 640 814 L640 396" fill="none" stroke="#4E545B" stroke-width="4" stroke-linecap="round"/>'
    o += f'<path id="ia-bal" d="{IABP["down"]}" fill="#EEF2FB" stroke="#5563B8" stroke-width="3"/>'
    o += vol("M330 470 C262 500 238 600 292 690 C340 760 450 760 492 680 C524 612 506 520 452 474 C420 452 370 452 330 470 Z", "mus", "ia-heart")
    o += '<g id="ia-cor">' + artery("M414 490 C444 524 472 584 468 652", 8) + artery("M380 486 C340 520 300 590 306 660", 8) + '</g>'
    return (o + _fp("f-ia-up", "M640 400 L640 380 C640 290 590 226 500 250 C424 276 394 380 400 470") + _fp("f-ia-cor1", "M414 490 C444 524 472 584 468 652")
            + _fp("f-ia-cor2", "M380 486 C340 520 300 590 306 660") + _fp("f-ia-out", "M400 470 C394 380 424 276 500 250 C590 226 640 290 640 380 L640 820") + _fp("f-ia-legs", "M640 700 L640 820"))

def balloon(cue=None, until=None, dur=.42):
    """The step that makes the balloon of iabp() pump (inflate and deflate) from a cue until another, or to the scene's end."""
    from sb import loop
    return loop("#ia-bal", cue, attr={"d": IABP["up"]}, dur=dur, **({"until": until} if until else {}))

SHEET = [("iabp()", lambda: iabp(), "190 100 600 920"), ("iabp, inflated", lambda: iabp().replace(IABP["down"], IABP["up"]), "190 100 600 920")]
