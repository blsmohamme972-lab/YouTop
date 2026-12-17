"""Rhythm strips, pressure tracings, the conduction system, pacemakers and defibrillators, arrhythmia surgery.

Everything here is drawn in the hand of atlas.py (light from the upper left, own-colour outlines, no text inside a drawing).
A film writes its labels itself with atlas.lab(); the constants below say where a leader should touch.

THE TRACES ARE COMPUTED, NOT SKETCHED.  A rhythm is first written as a score (when the atria fire, when the ventricles
fire, where a pacing spike falls); the electrocardiogram and every pressure curve are then played from that one score,
so an arterial pulse follows its own QRS, an a wave follows its own P wave, and a P wave that falls in systole gives a
cannon wave without being told to.  Every trace is one path of straight steps 8 ms apart ("M" and then only "L"), so
    * a film draws it along its length (drw("#id", dur=3)) or scrolls it (to("#id", x=-460)),
    * ANY TWO TRACES OF THE SAME LENGTH (same w, same secs) HAVE IDENTICAL COMMANDS and morph into each other:
      to("#ecg", attr={"d": ecgk.ecg("vf")}).

Paper: 25 mm/s and 10 mm/mV, fine lines every millimetre, bold every five (one bold box = 0.2 s and 0.5 mV).
"""
import math, random, bisect
import atlas as A
from atlas import _id, PAL, tube, cut, vol, cel, artery, gloss, ground, wall3, leaf, RED, BLUE, MIX, DEFS, STITCH, PATCH

INK = "#25282D"                       # the plate's ink: a trace on paper, a suture
DT = 0.008                            # seconds between two points of a trace
PAPER = dict(x=40, y=140, w=920, h=300)

# ------------------------------------------------------------------------------------------------ small tools
def _n(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s

def _pchip(K):
    """A smooth curve through the points K that never overshoots them (monotone cubic). Returns f(x)."""
    K = sorted(K); xs, ys = [K[0][0]], [K[0][1]]
    for x, y in K[1:]:
        if x - xs[-1] < 1e-6: ys[-1] = y
        else: xs.append(x); ys.append(y)
    n = len(xs)
    if n == 1: return lambda x: ys[0]
    h = [xs[i + 1] - xs[i] for i in range(n - 1)]; dl = [(ys[i + 1] - ys[i]) / h[i] for i in range(n - 1)]
    d = [0.0] * n; d[0], d[-1] = dl[0], dl[-1]
    for i in range(1, n - 1):
        if dl[i - 1] * dl[i] > 0:
            w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            d[i] = (w1 + w2) / (w1 / dl[i - 1] + w2 / dl[i])
    def f(x):
        if x <= xs[0]: return ys[0]
        if x >= xs[-1]: return ys[-1]
        i = bisect.bisect_right(xs, x) - 1; t = (x - xs[i]) / h[i]; t2, t3 = t * t, t * t * t
        return ((2 * t3 - 3 * t2 + 1) * ys[i] + (t3 - 2 * t2 + t) * h[i] * d[i] + (-2 * t3 + 3 * t2) * ys[i + 1] + (t3 - t2) * h[i] * d[i + 1])
    return f

def _path(vals, x, y, w, k):
    """One path through the samples: x runs from x to x + w, a value v is drawn k units above the line y."""
    n = len(vals) - 1
    return "M" + " L".join(f"{_n(x + w * i / n)} {_n(y - v * k)}" for i, v in enumerate(vals))

def _clamp(v, a, b): return a if v < a else b if v > b else v

# ------------------------------------------------------------------------------------------------ the score of a rhythm
RATES = dict(sinus=75, tachy=132, brady=42, af=142, afc=76, flutter=75, jet=186, junctional=52, svt=190, vt=172, vf=0, torsades=230,
             chb=40, avb1=70, wenckebach=78, mobitz2=72, rbbb=72, lbbb=72, stemi=78, longqt=62, pvc=74, apace=80, vpace=80, avpace=80,
             bivpace=80, track=80, nocapture=80, hidden=80, asystole=0)
RHYTHMS = sorted(RATES)

def _times(t0, t1, rr, phase):
    """Regular instants rr apart; the first one in the window falls phase * rr after t0. Runs a little beyond both ends."""
    t = t0 + phase * rr - 4 * rr; out = []
    while t < t1 + 2 * rr: out.append(t); t += rr
    return out

def _score(kind, t0, t1, rate, seed, o):
    """The score of one rhythm between t0 and t1 (seconds): atrial events A (t, type), ventricular events V (t, shape, opts),
    pacing spikes (t, chamber) and continuous activity B (t0, t1, name, opts)."""
    S = dict(A=[], V=[], spikes=[], B=[], af=False)
    rnd = random.Random(seed); rate = rate or RATES.get(kind, 75); rr = 60.0 / rate if rate else 1.0
    ph = o.get("phase", .42); st = o.get("st", 0) / 10.0; qtc = o.get("qtc", .41); win = lambda t: t0 - 1e-9 <= t < t1
    pr = o.get("pr") or (.16 if rate <= 100 else .14 if rate <= 150 else .12)
    vo = lambda **k: dict(dict(st=st, qtc=qtc, lead=o.get("lead")), **k)
    if kind in ("sinus", "tachy", "brady", "rbbb", "lbbb", "stemi", "longqt", "avb1"):
        m = {"rbbb": "rbbb", "lbbb": "lbbb"}.get(kind, "n")
        if kind == "stemi" and "st" not in o: st = .45
        if kind == "longqt": qtc = o.get("qtc", .62)
        if kind == "avb1": pr = o.get("pr", .34)
        for t in _times(t0, t1, rr, ph):
            if win(t): S["V"].append((t, m, vo(st=st, qtc=qtc)))
            if win(t - pr): S["A"].append((t - pr, "s"))
    elif kind == "pvc":                         # sinus rhythm; every `every`-th beat is replaced by an early wide beat and a pause
        ev = o.get("every", 3)
        for k, t in enumerate(_times(t0, t1, rr, ph)):
            if k % ev == ev - 1:
                if win(t - .36 * rr): S["V"].append((t - .36 * rr, "pvc", vo(mech=.4)))
            else:
                if win(t): S["V"].append((t, "n", vo()))
                if win(t - pr): S["A"].append((t - pr, "s"))
    elif kind in ("wenckebach", "mobitz2"):
        prs = o.get("prs") or ([.18, .27, .35, None] if kind == "wenckebach" else [.18, .18, None])
        for k, t in enumerate(_times(t0, t1, rr, ph)):
            if win(t): S["A"].append((t, "s"))
            p = prs[k % len(prs)]
            if p is not None and win(t + p): S["V"].append((t + p, "rbbb6" if kind == "mobitz2" else "n", vo()))
    elif kind == "chb":                         # the atria march on at their own rate; a slow escape rhythm below the block
        ar = 60.0 / o.get("arate", 94); esc = o.get("escape", "junctional")
        for t in _times(t0, t1, ar, .3):
            if win(t): S["A"].append((t, "s"))
        for t in _times(t0, t1, rr, ph):
            if win(t): S["V"].append((t, "n" if esc == "junctional" else "esc", vo()))
    elif kind in ("af", "afc"):
        S["af"] = True; S["B"].append((t0, t1, "af", dict(seed=seed, amp=o.get("f", 1.0))))
        t = t0 - 2 * rr; lo, hi = (.62, 1.55) if kind == "af" else (.6, 1.6)
        while t < t1 + rr:
            if win(t): S["V"].append((t, "n", vo(tamp=.6)))
            t += max(.27, rr * rnd.uniform(lo, hi) * (.94 if kind == "af" else 1))
    elif kind == "flutter":                     # saw-tooth at 300 a minute; every `block`-th wave is conducted
        fp = 60.0 / o.get("arate", 300); blk = o.get("block", 4); S["af"] = True
        S["B"].append((t0, t1, "fl", dict(period=fp, t0=t0)))
        k = 0; t = t0 + fp * .62 - 4 * fp * blk
        while t < t1 + fp:
            b = blk[k % len(blk)] if isinstance(blk, (list, tuple)) else blk
            if win(t): S["V"].append((t, "n", vo(tamp=.25)))
            t += fp * b; k += 1
    elif kind in ("jet", "junctional", "svt"):
        p = o.get("p", "retro" if kind == "svt" else "none")
        for t in _times(t0, t1, rr, ph):
            if win(t): S["V"].append((t, "n", vo(tamp=.7 if kind != "junctional" else 1)))
            if p == "retro" and win(t + .07): S["A"].append((t + .07, "r"))
            if p == "before" and win(t - .09): S["A"].append((t - .09, "r"))
        if p == "dissoc":                       # the atria still follow the sinus node, slower than the junction
            for t in _times(t0, t1, 60.0 / o.get("arate", 128), .55):
                if win(t): S["A"].append((t, "s"))
    elif kind == "vt":
        S["B"].append((t0, t1, "vt", dict(period=rr, t0=t0 + rr * (ph - 1))))
        for t in _times(t0, t1, rr, ph):
            if win(t): S["V"].append((t, "vt", vo(mech=o.get("mech", .32))))
        if o.get("p") == "dissoc":
            for t in _times(t0, t1, .78, .3):
                if win(t): S["A"].append((t, "s"))
    elif kind == "vf":
        S["B"].append((t0, t1, "vf", dict(seed=seed, amp=o.get("amp", .3 if o.get("fine") else 1.0))))
    elif kind == "torsades":
        S["B"].append((t0, t1, "tdp", dict(seed=seed, rate=rate, spindle=o.get("spindle", 1.5), t0=t0)))
    elif kind == "asystole":
        if o.get("p"):                          # "ventricular standstill": P waves alone
            for t in _times(t0, t1, .8, .3):
                if win(t): S["A"].append((t, "s"))
    elif kind in ("apace", "vpace", "avpace", "bivpace", "track", "nocapture", "hidden"):
        mode = o.get("mode") or dict(apace="a", vpace="v", avpace="av", bivpace="biv", track="track").get(kind, "av")
        cap = o.get("capture", 0 if kind in ("nocapture", "hidden") else 1); cap = cap if isinstance(cap, (list, tuple)) else [cap]
        avd = o.get("avd", .16); under = o.get("under", "vf" if kind == "hidden" else None)
        for k, t in enumerate(_times(t0, t1, rr, ph)):
            c = cap[k % len(cap)]; ca = c in (1, True, "a"); cv = c in (1, True, "v")
            if mode == "a":
                if win(t - .2): S["spikes"].append((t - .2, "a"))
                if ca and win(t - .2): S["A"].append((t - .19, "p"))
                if ca and win(t): S["V"].append((t, "n", vo()))
            elif mode == "track":               # the patient's own P wave is sensed, the ventricle is paced after it
                if win(t - avd): S["A"].append((t - avd, "s"))
                if win(t): S["spikes"].append((t, "v"))
                if cv and win(t): S["V"].append((t + DT, "vp", vo(mech=.95)))
            else:
                if mode in ("av", "biv") and o.get("a", True):
                    if win(t - avd): S["spikes"].append((t - avd, "a"))
                    if ca and win(t - avd): S["A"].append((t - avd + .01, "p"))
                if win(t): S["spikes"].append((t, "v"))
                if mode == "biv":
                    if win(t): S["spikes"].append((t + 3 * DT, "v"))
                    if cv and win(t): S["V"].append((t + 4 * DT, "biv", vo(mech=1.0)))
                elif cv and win(t): S["V"].append((t + DT, "vp", vo(mech=.9)))
        if under and under != "asystole":
            U = _score(under, t0, t1, o.get("urate"), seed + 3, dict(o.get("uo", {}), phase=.8))
            for k in ("A", "V", "B"): S[k] += U[k]
            S["af"] = S["af"] or U["af"]
    else:
        raise ValueError("unknown rhythm %r; one of %s" % (kind, ", ".join(RHYTHMS)))
    return S

def score(kind="sinus", secs=4.0, rate=None, seed=7, **o):
    """The score of a rhythm: a dict with A (atrial events), V (ventricular events), spikes, B (continuous activity).
    `kind` is a name of RHYTHMS, or a list of parts played one after the other:
    [("vf", 2.2), ("shock", .3), ("sinus", 3.5, dict(rate=90))]  (name, seconds, options)."""
    if isinstance(kind, dict): return kind
    if isinstance(kind, str):
        S = _score(kind, 0.0, secs, rate, seed, o); S["secs"] = secs; return S
    S = dict(A=[], V=[], spikes=[], B=[], af=False); t = 0.0
    for k, part in enumerate(kind):
        name, dur = part[0], part[1]; po = dict(o, **(part[2] if len(part) > 2 else {}))
        if name == "shock": S["B"].append((t, t + dur, "shock", {}))
        else:
            P = _score(name, t, t + dur, po.pop("rate", None), seed + k, po)
            for key in ("A", "V", "spikes", "B"): S[key] += P[key]
        t += dur
    S["secs"] = t
    for key in ("A", "V", "spikes"): S[key].sort(key=lambda e: e[0])
    return S

# ------------------------------------------------------------------------------------------------ the electrocardiogram
# QRS shapes: (milliseconds after the onset, millivolts). "smooth" ones are slurred (wide beats).
QRS = {
    "n":     dict(v=[(0, 0), (16, -.09), (40, 1.1), (56, -.24), (72, 0)], T=.28),
    "rbbb":  dict(v=[(0, 0), (16, .27), (32, -.38), (56, .46), (72, .9), (80, 1.0), (96, .66), (120, .08), (128, -.04)], T=-.2),             # V1: rSR'
    "rbbb6": dict(v=[(0, 0), (8, -.07), (32, 1.0), (48, .1), (64, -.3), (88, -.36), (112, -.18), (136, 0)], T=.26),                           # I, V6: a wide slurred S
    "lbbb":  dict(v=[(0, 0), (24, .5), (48, .93), (64, .8), (88, 1.0), (112, .68), (136, .2), (152, -.1)], T=-.34, st=-.1, smooth=True),      # I, V6: a broad notched R
    "lbbb1": dict(v=[(0, 0), (16, .07), (40, -.62), (72, -1.28), (96, -1.2), (128, -.5), (152, .14)], T=.4, st=.14, smooth=True),             # V1: a deep wide QS
    "vp":    dict(v=[(0, 0), (24, -.55), (56, -1.1), (80, -1.0), (104, -.84), (136, -.3), (160, .1)], T=.44, st=.1, smooth=True),             # paced from the right ventricular apex
    "biv":   dict(v=[(0, 0), (16, .22), (48, -.8), (64, -.7), (88, -.2), (104, .05)], T=.3, st=.04, smooth=True),                             # paced from both ventricles: narrower
    "pvc":   dict(v=[(0, 0), (24, .5), (56, 1.22), (80, 1.08), (112, .3), (144, -.26), (160, -.2)], T=-.5, st=-.16, smooth=True),
    "esc":   dict(v=[(0, 0), (24, .4), (56, 1.0), (80, .92), (112, .3), (144, -.2), (160, -.16)], T=-.4, st=-.12, smooth=True),
}

def _bump(v, t0, dur, amp, dt, peak=.5):
    """A rounded wave (a P wave) between t0 and t0 + dur."""
    i0, i1 = max(0, int(math.ceil(t0 / dt))), min(len(v) - 1, int((t0 + dur) / dt))
    for i in range(i0, i1 + 1):
        u = (i * dt - t0) / dur
        u = u / peak * .5 if u < peak else .5 + (u - peak) / (1 - peak) * .5
        v[i] += amp * .5 * (1 - math.cos(2 * math.pi * u))

def _qrst(v, tq, m, rr, op, dt):
    q = QRS[m]; i0 = int(round(tq / dt)); n = len(v); e = op.get("st", 0) + q.get("st", 0); amp = op.get("amp", 1.0)
    pts = [(ms / 1000.0, mv * amp) for ms, mv in q["v"]]
    if e > .05:                                      # an elevated J point lifts the end of the QRS: the S wave goes
        pts = [(t, max(y, e * _clamp((t - pts[1][0]) / (pts[-1][0] - pts[1][0]), 0, 1) ** .7) if k > 1 else y) for k, (t, y) in enumerate(pts)]
    tj = pts[-1][0]; pts[-1] = (tj, e if abs(e) > .05 else pts[-1][1])
    qt = _clamp(op.get("qtc", .41) * math.sqrt(_clamp(rr, .3, 1.25)), tj + .12, 1.2) + (tj - .072) * .8
    td = .46 * (qt - tj) + .05; t1 = qt - td; tp = t1 + .6 * td; ta = q["T"] * op.get("tamp", 1.0) * amp
    if e > .05: K = pts[-1:] + [(tj + .05, e + .06 + .2 * e), (tp - .02, e * .95 + abs(ta) * (1 + .7 * e)), (qt + .03, 0), (qt + .2, 0)]      # a dome: the ST segment runs straight into the T wave
    elif e < -.05: K = pts[-1:] + [(t1 + .02, e * 1.1), (tp, ta * .7 + e * .2), (qt, 0), (qt + .2, 0)]
    else: K = pts[-1:] + [(t1, pts[-1][1] * .4 + .02 * (1 if ta > 0 else -1)), (tp, ta), (qt, 0), (qt + .2, 0)]
    f = _pchip(pts) if q.get("smooth") else None; g = _pchip(K)
    for i in range(max(0, i0), min(n, i0 + int((qt + .06) / dt) + 1)):
        t = (i - i0) * dt
        if t <= tj:
            if f: v[i] += f(t)
            else:
                for (ta_, ya), (tb, yb) in zip(pts, pts[1:]):
                    if ta_ <= t <= tb + 1e-9: v[i] += ya + (yb - ya) * (t - ta_) / (tb - ta_); break
        else: v[i] += g(t)

def _af_base(t, P):
    return sum(a * math.sin(2 * math.pi * f * t + p) * (.55 + .45 * math.sin(2 * math.pi * g * t + q)) for a, f, p, g, q in P)

def _ecg_vals(S, n, dt, o):
    v = [0.0] * (n + 1); V = sorted(S["V"], key=lambda e: e[0]); rrs = [b[0] - a[0] for a, b in zip(V, V[1:])]
    mean = sorted(rrs)[len(rrs) // 2] if rrs else .8
    for t, typ in S["A"]:
        if typ == "s": _bump(v, t, .1, .17 * o.get("pamp", 1), dt, .5)
        elif typ == "p": _bump(v, t, .12, .15, dt, .45)
        else: _bump(v, t, .08, -.16, dt, .5)
    for k, (t, m, op) in enumerate(V):
        if m == "vt": continue
        lead = op.get("lead"); mm = {("lbbb", "V1"): "lbbb1", ("rbbb", "V6"): "rbbb6", ("rbbb", "I"): "rbbb6"}.get((m, lead), m)
        _qrst(v, t, mm, rrs[k - 1] if k else mean, op, dt)
    for t0, t1, name, P in S["B"]:
        i0, i1 = max(0, int(math.ceil(t0 / dt))), min(n, int(t1 / dt)); edge = lambda t: _clamp(min(t - t0, t1 - t) / .06, 0, 1)
        if name == "af":
            r = random.Random(P["seed"] + 11); W = [(r.uniform(.018, .04) * P["amp"], r.uniform(4.6, 9.5), r.uniform(0, 6.3), r.uniform(.3, 1.1), r.uniform(0, 6.3)) for _ in range(5)]
            for i in range(i0, i1 + 1): v[i] += _af_base(i * dt, W)
        elif name == "fl":                           # a slow fall and a quick rise, again and again: the saw-tooth
            f = _pchip([(-.15, -.02), (0, .09), (.34, -.04), (.7, -.2), (.85, -.02), (1, .09), (1.34, -.04)])
            for i in range(i0, i1 + 1): v[i] += f(((i * dt - P["t0"]) / P["period"]) % 1.0)
        elif name == "vt":                           # wide beats that run into one another: no flat line between them
            f = _pchip([(-.3, -.72), (0, -.16), (.19, 1.22), (.46, 0.02), (.7, -.74), (1, -.16), (1.19, 1.22)])
            for i in range(i0, i1 + 1): v[i] += f(((i * dt - P["t0"]) / P["period"]) % 1.0) * edge(i * dt) ** .5
        elif name == "vf":
            r = random.Random(P["seed"] + 5); W = [(r.uniform(.12, .34) * P["amp"], r.uniform(3.2, 7.4), r.uniform(0, 6.3), r.uniform(.2, .7), r.uniform(0, 6.3)) for _ in range(7)]
            for i in range(i0, i1 + 1): v[i] += _af_base(i * dt, W) * edge(i * dt)
        elif name == "tdp":                          # fast wide beats whose points turn about the baseline, in spindles
            fq = P["rate"] / 60.0; sp = P["spindle"]
            for i in range(i0, i1 + 1):
                t = i * dt - P["t0"]; env = math.sin(math.pi * (t / sp + .28)); ph = 2 * math.pi * fq * t
                v[i] += 1.05 * (env * (math.sin(ph) - .24 * math.cos(2 * ph)) + .1 * math.sin(ph * .5)) * edge(i * dt) ** .5
        elif name == "shock":                        # the defibrillator's artefact, then a stunned flat line
            for i in range(i0, i1 + 1):
                u = (i * dt - t0)
                v[i] = (1.9 if u < .024 else -1.5 if u < .05 else -1.5 * math.exp(-(u - .05) / .05))
    for t, ch in S["spikes"]:
        i = int(round(t / dt))
        if 0 <= i <= n: v[i] += .78 if ch == "v" else .62
    lim = o.get("clip", 1.95)
    return [_clamp(x, -lim, lim) for x in v]

def ecg(kind="sinus", x=40, y=326, w=920, secs=4.0, rate=None, gain=1.0, seed=7, **o):
    """Path data of a rhythm strip, one long path (M, then L every 8 ms) from (x, y) to (x + w, y): y is the baseline.
    The paper speed is fixed by w and secs (25 mm/s, so one millimetre is w / secs / 25 units; with the defaults 9.2 units);
    one millivolt is ten millimetres times `gain`. The defaults fit strip() and paper(): ecgk.ecg("vf") morphs the trace of
    ecgk.strip("sinus"). Any two results with the same w and secs have identical commands.

    kind (default rate a minute; give rate= to change it):
      "sinus" 75 · "tachy" sinus tachycardia 132 · "brady" sinus bradycardia 42
      "af" atrial fibrillation with a fast ventricular rate (about 140): no P waves, a fine wavy baseline, QRS at irregular
           intervals · "afc" the same, rate controlled (about 75)
      "flutter" saw-tooth waves at 300 with 4:1 conduction (block=2 for 2:1, block=(2, 4) for a varying block)
      "jet" junctional ectopic tachycardia 186: narrow, regular, no P waves (p="dissoc": slower sinus P waves march through,
           arate=128; p="retro": an inverted P after every QRS) · "junctional" a junctional rhythm at 52 · "svt" re-entry
           tachycardia 190 with a small retrograde P in the end of each QRS
      "vt" monomorphic ventricular tachycardia 172 · "vf" ventricular fibrillation (fine=True for fine fibrillation)
      "torsades" · "asystole" (p=True leaves P waves: ventricular standstill)
      "chb" complete heart block: P waves at 94 march through a slow escape rhythm at 40 (escape="ventricular" for a wide one;
           arate=) · "avb1" first-degree block (PR 0.34 s) · "wenckebach" (4:3) · "mobitz2" (3:2, wide QRS)
      "rbbb" (rSR' as in V1; lead="V6" for the wide slurred S) · "lbbb" (broad notched R as in V6; lead="V1" for the deep QS)
      "stemi" ST elevation (st=4.5 mm; any sinus kind takes st=, negative for depression: st=0 is the same strip resolved)
      "longqt" (qtc=0.62) · "pvc" sinus rhythm with ventricular ectopic beats (every=3: every third beat)
      pacing at 80: "apace" atrial spike, P, own narrow QRS · "vpace" ventricular spike and a wide QRS · "avpace" both spikes
           (dual chamber, avd=0.16 s) · "track" own P wave, then a ventricular spike · "bivpace" two close ventricular spikes
           and a narrower QRS · "nocapture" spikes with nothing after them (mode="v" or "a" for one chamber;
           capture=(1, 1, 0) for a loss of capture every third beat, "a" or "v" for one chamber only;
           under="chb", "junctional" … for the patient's own rhythm underneath) · "hidden" spikes that march through a
           rhythm they hide (under="vf" by default; under="vf", uo=dict(fine=True) for fine fibrillation)
      a list plays parts one after the other: [("pvc", 1.6), ("vf", 1.6), ("shock", .25), ("sinus", 2.55)] (their seconds must
           add up to secs)."""
    S = score(kind, secs, rate, seed, **o); n = int(round(secs / DT)); k = w / secs / 25.0 * 10 * gain
    return _path(_ecg_vals(S, n, DT, o), x, y, w, k)

# ------------------------------------------------------------------------------------------------ paper and traces
TRACE = dict(ink=INK, ecg="#79B09F", art=PAL["art"][1], ven=PAL["ven"][2], pa=PAL["gold"][2], lv=PAL["art"][2], rv=PAL["ven"][2],
             la=PAL["mix"][2], ao=PAL["art"][1], wedge=PAL["mix"][2], ra=PAL["ven"][2], cvp=PAL["ven"][2])
SCREEN = dict(ecg="#79B09F", art=PAL["art"][0], cvp=PAL["ven"][0], pa=PAL["fat"][1], spo2=PAL["neu"][0])

def paper(x=40, y=140, w=920, h=300, mm=9.2, ident="paper", shadow=True):
    """A strip of graph paper: fine lines every mm units, bold every five. Id: #<ident>. No trace on it."""
    f, b, c = _id(), _id(), _id(); fine, bold, edge = PAL["mus"][0], PAL["mus"][1], PAL["bone"][3]
    o = f'<g id="{ident}"><defs><pattern id="{f}" x="{x}" y="{y}" width="{mm}" height="{mm}" patternUnits="userSpaceOnUse"><path d="M{mm} 0 V{mm} H0" fill="none" stroke="{fine}" stroke-width="1"/></pattern>'
    o += f'<pattern id="{b}" x="{x}" y="{y}" width="{mm * 5}" height="{mm * 5}" patternUnits="userSpaceOnUse"><path d="M{mm * 5} 0 V{mm * 5} H0" fill="none" stroke="{bold}" stroke-width="2.2"/></pattern>'
    o += f'<clipPath id="{c}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7"/></clipPath></defs>'
    if shadow: o += f'<rect x="{x + 5}" y="{y + 8}" width="{w}" height="{h}" rx="9" fill="{INK}" opacity=".1"/>'
    o += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{PAL["bone"][0]}"/>'
    o += f'<g clip-path="url(#{c})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{f})"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{b})"/></g>'
    return o + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="none" stroke="{edge}" stroke-width="2.5"/></g>'

def trace(d, ident, color="ink", sw=4.4, clip=None):
    """One trace: a single <path id=ident> (so that a film can draw it along its length). color: a key of TRACE or a colour.
    clip: (x, y, w, h) keeps it inside a window even when the film moves it."""
    p = f'<path id="{ident}" d="{d}" fill="none" stroke="{TRACE.get(color, color)}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>'
    if not clip: return p
    c = _id(); return f'<clipPath id="{c}"><rect x="{clip[0]}" y="{clip[1]}" width="{clip[2]}" height="{clip[3]}" rx="6"/></clipPath><g clip-path="url(#{c})">{p}</g>'

def strip(kind="sinus", ident="ecg", x=40, y=140, w=920, h=300, secs=4.0, base=.62, scroll=0.0, color="ink", **o):
    """A rhythm strip on its paper. Ids: #<ident>-paper (the paper alone) and #<ident> (the trace, one path, clipped to the paper).
    The baseline lies at y + base * h (with the defaults y 326, which is ecg()'s default: ecg(kind2) morphs this trace).
    scroll: seconds of trace drawn beyond the right edge of the paper; move #<ident> to the left by scroll * w / secs to run it past.
    Everything else as ecg(). Seen as on a monitor or a recorder: time runs to the right."""
    d = ecg(kind, x, y + base * h, w * (secs + scroll) / secs, secs + scroll, **o)
    return paper(x, y, w, h, w / secs / 25.0, ident + "-paper") + trace(d, ident, color, clip=(x, y, w, h))
