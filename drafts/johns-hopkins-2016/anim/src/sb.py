"""Helpers to write a storyboard as Python and save it as JSON in drafts/."""
import json, os, sys, subprocess, re
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))      # drafts/<book>/anim
STEPKEYS = {'cue','at','dur','ease','note','pop','stagger','opacity','repeat','yoyo','times','scale','until','count','r','color','loop','bpm','origin','pad','view','dim'}
LOOK = os.environ.get("YOUTOP_LOOK", "plate") or None      # the pale anatomy-plate look (docs/animation-guide.md); None for the first fifty's dark page
def Q(say, text, ask=None, facts=None):
    d = {"type": "question", "say": say, "text": text}
    if facts: d["facts"] = facts
    if ask: d["ask"] = ask
    return d
def A(say, options, correct, statement):
    return {"type": "answer", "say": say, "options": options, "correct": correct, "statement": statement}
DIV = {"type": "divider", "say": "Additional info."}
def _st(do, target, cue, kw):
    d = {}
    if cue: d["cue"] = cue
    d["do"] = do
    if target: d["target"] = target
    d.update(kw)
    return d
def show(t, cue=None, **kw): return _st("show", t, cue, kw)
def hide(t, cue=None, **kw): return _st("hide", t, cue, kw)
def drw(t, cue=None, **kw): return _st("draw", t, cue, kw)
def pulse(t, cue=None, **kw): return _st("pulse", t, cue, kw)
def to(t, cue=None, **kw):
    step = {k: v for k, v in kw.items() if k in STEPKEYS - {'opacity','scale','r'}}
    props = {k: v for k, v in kw.items() if k not in step}
    d = _st("to", t, cue, step); d["to"] = props
    return d
def flow(path, cue=None, **kw):
    d = {}
    if cue: d["cue"] = cue
    d["do"] = "flow"; d["path"] = path; d.update(kw)
    return d
def cam(target=None, cue=None, **kw):
    """The camera closes on a part: cam("#root", "c") (pad=60 for more room), or on a box: cam(None, "c", view="300 200 400 400");
    cam(cue="c") opens on the whole drawing again."""
    return _st("cam", target, cue, kw)
def spot(target=None, cue=None, **kw):
    """A spotlight: everything but the part dims: spot("#lv", "c"); spot(cue="c") brings the light back."""
    return _st("spot", target, cue, kw)
def beat(t, cue=None, **kw):
    """A heart at work: the part squeezes and relaxes until the cue named in until= (or the end of the scene): beat("#heart", "c", until="stop", bpm=70)."""
    return _st("beat", t, cue, kw)
def loop(t, cue=None, **kw):
    """A change that goes there and back again and again until the cue named in until=: loop("#leaflet", "c", until="x", attr={"d": OPEN}, dur=.5)."""
    kw["loop"] = True
    return to(t, cue, **kw)
def morph(t, d, cue=None, **kw):
    """One outline becomes another, whatever their commands (path data, or "#id" of another path in the drawing)."""
    return to(t, cue, morphSVG=d, **kw)
def note(text, cue=None):
    """A note alone (no motion): a show of nothing is not allowed, so it rides on a harmless step."""
    raise NotImplementedError
def SVG(vb, body):
    return '<svg viewBox="%s" xmlns="http://www.w3.org/2000/svg">\n%s\n</svg>\n' % (vb, body.strip('\n'))
def D(title, say, svg, steps, hidden=None, view=None, fit=None):
    d = {"type": "draw", "title": title, "say": say, "svg": svg, "hidden": hidden or [], "steps": steps}
    if view: d["view"] = view          # a frame of your own, "x y w h"; without it the player frames the drawing on what it shows
    if fit is False: d["fit"] = False  # keep the frame the svg was written with
    return d
def F(title, say, image, cite, marks, crop=None, draw=None):
    d = {"type": "figure", "say": say, "title": title, "image": image, "cite": cite, "marks": marks}
    if crop: d["crop"] = crop
    if draw: d["draw"] = draw
    return d
def M(kind, cue, **kw):
    d = {"cue": cue, "kind": kind}; d.update(kw); return d
def P(title, say, items): return {"type": "points", "say": say, "title": title, "items": items}
def I(cue, text, sub=None, tone=None, icon=None):
    d = {"cue": cue, "text": text}
    if sub: d["sub"] = sub
    if tone: d["tone"] = tone
    if icon: d["icon"] = icon
    return d
def CH(title, say, steps): return {"type": "chain", "say": say, "title": title, "steps": steps}
def CMP(title, say, a, b): return {"type": "compare", "say": say, "title": title, "sides": [a, b]}
def SIDE(cue, title, tone, lines): return {"cue": cue, "title": title, "tone": tone, "lines": lines}
def WN(say, items): return {"type": "whynot", "say": say, "items": items}
def W(cue, option, why, text=None):
    """One wrong option and why it is wrong. option: its number (0 for A). text: a shorter wording for the screen (the option's own words when left out)."""
    d = {"cue": cue, "option": option, "why": why}
    if text: d["text"] = text
    return d
def _key(x): return re.sub(r"[^a-z0-9]+", " ", re.sub(r"\*\*|\{\+|\+\}|\{-|-\}", "", str(x)).lower()).strip()
def _which(words, options, right):
    """The number of the wrong option that an older source named by its words; None when none is clearly meant."""
    right = right if isinstance(right, list) else [right]
    k = _key(words)
    hits = [i for i, o in enumerate(options) if i not in right and (_key(o) == k or (len(k) > 3 and k in _key(o)) or (len(_key(o)) > 3 and _key(o) in k))]
    return hits[0] if len(hits) == 1 else None
def NUM(title, say, cue, value, unit=None, prefix=None, caption=None, sub=None):
    d = {"type": "number", "say": say, "title": title, "cue": cue, "value": value}
    for k, v in (("unit", unit), ("prefix", prefix), ("caption", caption), ("sub", sub)):
        if v: d[k] = v
    return d
def TB(title, say, head, rows): return {"type": "table", "say": say, "title": title, "head": head, "rows": rows}
def ROW(cells, cue=None, hi=False):
    d = {"cells": cells}
    if cue: d["cue"] = cue
    if hi: d["hi"] = True
    return d
def R(say, lines, answer):
    return {"type": "recap", "say": say, "lines": [{"cue": c, "text": t} for c, t in lines], "answer": answer}
def _tidy(x, key=None):
    """Punctuation right after a marked word would wrap to the next line alone: take it inside the mark."""
    if isinstance(x, dict):
        return {k: (v if k in ("say", "svg", "image", "cite") else _tidy(v, k)) for k, v in x.items()}
    if isinstance(x, list):
        return [_tidy(v, key) for v in x]
    if isinstance(x, str):
        x = re.sub(r"\*\*(.+?)\*\*([,.:;?!]+)", r"**\1\2**", x)
        x = re.sub(r"\{\+(.+?)\+\}([,.:;?!]+)", r"{+\1\2+}", x)
        x = re.sub(r"\{-(.+?)-\}([,.:;?!]+)", r"{-\1\2-}", x)
    return x
BOOKS = {"jh": ("johns-hopkins-2016", "jh-q%04d", "Johns Hopkins"), "shahzad": ("shahzad-2015", "shahzad-q%04d", "Shahzad"),
         "medcos": ("medcosmos-cardiac", "medcos-q%04d", "MedCosmos"), "sesat": ("sesat-13", "sesat-q%04d", "SESAT 13"),
         "sesats12": ("sesats-12", "sesats12-q%04d", "SESATS 12")}
BOOK = os.environ.get("YOUTOP_ANIM_BOOK", "jh")      # which book save() writes for (run.py sets it from "shahzad:24")
def save(n, topic, ref, scenes):
    scenes = _tidy(scenes)
    bid, pat, name = BOOKS[BOOK]
    lid = pat % n; out = os.path.join(OUT, '..', '..', bid, 'anim'); os.makedirs(out, exist_ok=True)
    for i, sc in enumerate(scenes):      # the same drawing in two scenes must not share mask and gradient ids (a hidden mask hides what it masks)
        if sc.get('svg'): sc['svg'] = re.sub(r'(id="|url\(#)k(\d+)', lambda m: '%ss%dk%s' % (m.group(1), i, m.group(2)), sc['svg'])
    ans = next((sc for sc in scenes if sc.get("type") == "answer"), None)
    for sc in scenes:      # a source written before the present standard names a wrong option by its words
        for it in sc.get("items", []) if sc.get("type") == "whynot" and ans else []:
            if isinstance(it.get("option"), str):
                i = _which(it["option"], ans["options"], ans["correct"])
                if i is None: raise ValueError('whynot: "%s" is not clearly one of the wrong options; give its number (0 for A)' % it["option"])
                it.setdefault("text", it["option"]); it["option"] = i
    b = {"id": lid, "std": 3, "topic": topic, "source": name + " · Q" + ref, "scenes": scenes}
    if LOOK: b["look"] = LOOK
    with open(os.path.join(out, lid + '.json'), 'w', encoding='utf-8') as f:
        json.dump(b, f, ensure_ascii=False, indent=1); f.write('\n')
    return lid
