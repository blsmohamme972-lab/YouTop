#!/usr/bin/env python3
"""Makes a lesson's "Animation": a one-minute English film that explains the question and its
answer, with a voice and pictures that move exactly when the voice says them.

    python3 tools/anim/anim.py check   <storyboard.json> [--published <export folder>]
    python3 tools/anim/anim.py preview <storyboard.json>      # voice + a sheet of key moments to look at
    python3 tools/anim/anim.py bundle  <storyboard.json>      # the file the app plays: build/<id>/<id>.anim
    python3 tools/anim/anim.py attach  <export> <storyboard.json> ...   # into an export of the lessons, for publish.py
    python3 tools/anim/anim.py page    <storyboard.json>      # one page that plays it live, to show the owner
    python3 tools/anim/anim.py render  <storyboard.json>      # a film file, only if one is ever wanted

A storyboard is a list of scenes; each has "say" (what the voice says) and what the screen shows.
A name in braces inside "say", like {tight}, marks the instant something on the screen appears:
give that thing "cue": "tight". docs/animation-guide.md describes every scene.

Needs: the voice environment of voice.py (edge-tts), node with playwright, ffmpeg, and
`npm install` done once in tools/anim (tools/anim/setup.sh).
"""
import argparse, asyncio, hashlib, json, os, re, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RATE = 48000
VOICE = {"voice": "en-US-AvaMultilingualNeural", "rate": "-5%", "pitch": "+0Hz"}
LEAD_IN, GAP, SCENE_LEAD, TAIL = 0.8, 0.42, 0.45, 1.5
CAPTION = 40      # letters in one caption line
MARK = re.compile(r"\{([A-Za-z][A-Za-z0-9_]*)\}")
TYPES = {"question", "answer", "divider", "figure", "draw", "points", "chain", "compare", "whynot", "number", "table", "recap"}


def fail(msg):
    sys.exit("anim: " + msg)


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, **kw)
    if r.returncode:
        fail(" ".join(map(str, cmd[:3])) + " ...\n" + r.stderr.decode(errors="replace")[-1500:])
    return r.stdout


def load(path):
    board = json.loads(Path(path).read_text(encoding="utf-8"))
    board.setdefault("id", Path(path).stem)
    return board


def clean_say(say):
    """The spoken text without its {cue} marks, and where each mark stood in it."""
    say = " ".join(say) if isinstance(say, list) else say
    out, cues, last = [], {}, 0
    for m in MARK.finditer(say):
        out.append(say[last:m.start()])
        text = "".join(out)
        cues[m.group(1)] = len(re.sub(r"\s+", " ", text).lstrip())
        last = m.end()
    out.append(say[last:])
    text = re.sub(r"\s+", " ", "".join(out)).strip()
    return text, cues


# ------------------------------------------------------------------ voice

async def tts(text, voice, cache):
    if model := os.environ.get("YOUTOP_KOKORO"):
        from kokoro_voice import synthesize
        return synthesize(text, model, cache, float(os.getenv("YOUTOP_KOKORO_SPEED", ".925")))
    if model := os.environ.get("YOUTOP_PIPER"):
        from piper_voice import synthesize
        return synthesize(text, model, cache, float(os.getenv("YOUTOP_PIPER_LENGTH", "1.11")))
    import edge_tts
    key = hashlib.sha1(json.dumps([text, voice], sort_keys=True).encode()).hexdigest()[:20]
    mp3, meta = cache / (key + ".mp3"), cache / (key + ".json")
    if mp3.exists() and meta.exists():
        return mp3, json.loads(meta.read_text())
    last = None
    for attempt in range(6):
        try:
            com = edge_tts.Communicate(text, voice["voice"], rate=voice["rate"], pitch=voice["pitch"], boundary="WordBoundary")
            audio, words = bytearray(), []
            async for ch in com.stream():
                if ch["type"] == "audio":
                    audio += ch["data"]
                elif ch["type"] == "WordBoundary":
                    words.append({"t": ch["offset"] / 1e7, "d": ch["duration"] / 1e7, "text": ch["text"]})
            if len(audio) > 2000 and words:
                mp3.write_bytes(audio)
                meta.write_text(json.dumps(words))
                return mp3, words
            last = "empty sound"
        except Exception as e:      # the voice service drops a request now and then
            last = e
        await asyncio.sleep(1.5 * (attempt + 1))
    fail(f"the voice service gave no sound for: {text[:60]}... ({last})")


def pcm(mp3):
    return run(["ffmpeg", "-v", "error", "-i", str(mp3), "-f", "s16le", "-ac", "1", "-ar", str(RATE), "-"])


def place_words(text, words):
    """Finds each spoken word in the text, so a {cue} mark can be turned into a time."""
    low, pos, out = text.lower(), 0, []
    for w in words:
        i = low.find(w["text"].lower(), pos)
        if i < 0 or i - pos > 40:
            first = w["text"].split()[0].lower() if w["text"].split() else ""
            j = low.find(first, pos) if first else -1
            i = j if 0 <= j - pos <= 40 else pos
        out.append(i)
        pos = max(pos, i + max(1, len(w["text"])))
    return out


def voice(board, build):
    cache = build / "tts"
    cache.mkdir(parents=True, exist_ok=True)
    v = dict(VOICE, **board.get("voiceSettings", {}))
    if board.get("voice"):
        v["voice"] = board["voice"]
    sound, scenes, captions, t = bytearray(), [], [], LEAD_IN
    for n, sc in enumerate(board["scenes"]):
        text, marks = clean_say(sc.get("say", ""))
        if not text:
            fail(f'scene {n + 1} has no "say"')
        mp3, words = asyncio.run(tts(text, v, cache))
        data = pcm(mp3)
        end = words[-1]["t"] + words[-1]["d"]
        data = data[: 2 * int(RATE * min(len(data) / 2 / RATE, end + 0.22))]
        a0 = t
        sound += bytes(2 * int(RATE * a0) - len(sound)) if 2 * int(RATE * a0) > len(sound) else b""
        sound += data
        where = place_words(text, words)
        cues = {}
        for name, p in marks.items():
            later = [w["t"] for w, i in zip(words, where) if i >= p]
            cues[name] = round(a0 + (later[0] if later else end), 3)
        # sentences, and the short phrases shown as captions (a sentence in lines of even length)
        shown = [text[where[i]: where[i + 1] if i + 1 < len(words) else len(text)].strip() or w["text"] for i, w in enumerate(words)]
        sentences, sent = [], []
        for i, w in enumerate(words):
            sent.append(i)
            if re.search(r"[.?!:;]$", shown[i]) or i == len(words) - 1:
                sentences.append({"t0": round(a0 + words[sent[0]]["t"], 3), "t1": round(a0 + w["t"] + w["d"], 3)})
                total = sum(len(shown[j]) + 1 for j in sent)
                parts = max(1, -(-total // CAPTION))
                line, got, done = [], 0, 0
                for k, j in enumerate(sent):
                    line.append(j)
                    got += len(shown[j]) + 1
                    left = len(sent) - k - 1
                    comma = bool(re.search(r"[,)\u2014]$", shown[j]))
                    full = got >= total * (done + 1) / parts - (9 if comma else 0)
                    if left == 0 or (full and done + 1 < parts and left >= 2 and len(line) >= 2):
                        lw = words[line[-1]]
                        captions.append({"t0": round(a0 + words[line[0]]["t"], 3), "t1": round(a0 + lw["t"] + lw["d"] + (0.3 if left == 0 else 0.02), 3),
                                         "words": [{"t": round(a0 + words[x]["t"], 3), "text": shown[x]} for x in line]})
                        line, done = [], done + 1
                sent = []
        a1 = a0 + end
        scenes.append({"start": round(max(0.15, a0 - SCENE_LEAD), 3), "a0": round(a0, 3), "a1": round(a1, 3), "cues": cues,
                       "sentences": sentences, "words": [{"t": round(a0 + w["t"], 3), "d": w["d"], "text": w["text"]} for w in words]})
        t = a0 + len(data) / 2 / RATE + float(sc.get("pause", GAP))
    duration = scenes[-1]["a1"] + TAIL
    for i, s in enumerate(scenes):
        s["end"] = scenes[i + 1]["start"] if i + 1 < len(scenes) else round(duration, 3)
    for a, b in zip(captions, captions[1:]):
        # Aligned speech can have contiguous words. Leave room for the player's
        # fade-out and fade-in, keeping the last word of even a fast line visible.
        if os.environ.get("YOUTOP_PIPER") or os.environ.get("YOUTOP_KOKORO"):
            a["t1"] = min(a["t1"], max(a["words"][-1]["t"] + 0.04, b["t0"] - 0.20))
        a["t1"] = min(a["t1"], b["t0"] - 0.02)
    sound += bytes(max(0, 2 * int(RATE * duration) - len(sound)))
    raw = build / "voice.raw"
    raw.write_bytes(sound)
    run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(RATE), "-ac", "1", "-i", str(raw),
         "-af", "highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", str(RATE),
         # loudnorm pads its final analysis block. End playback with the storyboard.
         "-t", f"{duration:.3f}", "-c:a", "aac", "-b:a", "64k", str(build / "voice.m4a")])
    raw.unlink()
    timing = {"duration": round(duration, 3), "scenes": scenes, "captions": captions}
    (build / "timing.json").write_text(json.dumps(timing, ensure_ascii=False))
    return timing


# ------------------------------------------------------------------ checks

def text_of(x):
    return x if isinstance(x, str) else x.get("text", "")


def letter_only(x):
    """"D." or "**D**": a letter where the screen should show the answer's words."""
    return bool(re.fullmatch(r"\(?[A-Ha-h]\)?[.:)]?", re.sub(r"\*\*|\{\+|\+\}|\{-|-\}", "", str(x or "")).strip()))


def check_standard(board, bad, warn):
    """The present standard, for a storyboard that says "std": 3 (every film written since 2026-12-13; sb.save()
    writes it). Films made before it were published without these rules and still play."""
    sc = board["scenes"]
    a = sc[1] if len(sc) > 1 and sc[1].get("type") == "answer" else {}
    opts = a.get("options", [])
    right = a.get("correct")
    right = right if isinstance(right, list) else [right]
    st = a.get("statement", "")
    if letter_only(st):
        bad.append("answer: the statement is only a letter; write the right answer as one plain sentence")
    elif st and len(re.sub(r"\*\*|\{\+|\+\}|\{-|-\}", "", st).split()) < 3:
        bad.append("answer: the statement must be a sentence (three words at least)")
    for n, s in enumerate(sc):
        if s["type"] == "whynot":
            seen = set()
            for it in s.get("items", []):
                o = it.get("option")
                if isinstance(o, bool) or not isinstance(o, int) or not 0 <= o < len(opts):
                    bad.append(f'scene {n + 1} (whynot): "option" must be the number of a wrong option (0 for A), not {o!r}')
                elif o in right:
                    bad.append(f"scene {n + 1} (whynot): option {'ABCDEFGH'[o]} is the right answer")
                elif o in seen:
                    bad.append(f"scene {n + 1} (whynot): option {'ABCDEFGH'[o]} is explained twice")
                seen.add(o)
        if s["type"] == "recap" and letter_only(s.get("answer", "")):
            bad.append("recap: the answer is only a letter; write the answer's words")
    if sum(1 for s in sc if s["type"] in ("draw", "figure")) < 2:
        bad.append("fewer than two scenes with a drawing or a picture: a film explains with pictures that move, not with lists")
    steps = [st for d in drawings(board) for st in d.get("steps", [])]
    if sum(1 for st in steps if st.get("do") in ("to", "flow", "beat")) < 2:
        bad.append('nothing really moves: the drawings need at least two steps that move or change something ("to", "flow", "beat"), not only parts that appear')
    if sum(1 for s in sc[3:-1] if s["type"] in ("points", "chain", "compare", "table", "number")) > 1:
        warn.append("more than one screen of plain text between the drawings; show it in a drawing instead")


def check(board, base, published=None, timing=None):
    """The owner's rules for an Animation, and everything that would look wrong on the screen."""
    bad, warn, sc = [], [], board.get("scenes", [])
    kinds = [s.get("type") for s in sc]
    for n, s in enumerate(sc):
        if s.get("type") not in TYPES:
            bad.append(f'scene {n + 1}: unknown type "{s.get("type")}"')
        if not s.get("say"):
            bad.append(f'scene {n + 1}: no "say"')
    if bad:
        return bad, warn
    # the owner's order: the question, the right answer said plainly, then "Additional info", then the rest
    if kinds[:3] != ["question", "answer", "divider"]:
        bad.append('the film must open with: question, answer, divider ("Additional info")')
    else:
        q, a, d = sc[0], sc[1], sc[2]
        if not clean_say(d["say"])[0].lower().startswith("additional info"):
            bad.append('the divider must say "Additional info"')
        marks = clean_say(a["say"])[1]
        for need in ("reveal", "state"):
            if need not in marks:
                bad.append(f'answer: its "say" needs the mark {{{need}}}')
        if not a.get("statement"):
            bad.append('answer: no "statement" (the right answer as one plain sentence)')
        elif len(a["statement"]) > 120:
            bad.append("answer: the statement is longer than 120 letters")
        if len(q.get("text", "")) > 300:
            bad.append("question: the text on the screen is longer than 300 letters; shorten the case to its key facts")
        if len(q.get("facts", [])) > 6:
            bad.append("question: more than 6 facts")
        opts = a.get("options", [])
        right = a.get("correct")
        right = right if isinstance(right, list) else [right]
        if not opts or any(not isinstance(r, int) or not 0 <= r < len(opts) for r in right):
            bad.append("answer: options or correct are wrong")
        if any(len(o) > 90 for o in opts):
            bad.append("answer: an option is longer than 90 letters; shorten it without changing its meaning")
        if published is not None:
            lesson = find_lesson(published, board["id"])
            if lesson is None:
                bad.append(f'no published lesson "{board["id"]}"')
            else:
                quiz = lesson["quiz"][0]
                want = sorted(quiz.get("answers") or [quiz["answer"]])
                if sorted(right) != want:
                    bad.append(f"answer: correct is {right} but the lesson's answer is {want}")
                if len(opts) != len(quiz["options"]):
                    bad.append(f"answer: {len(opts)} options but the lesson has {len(quiz['options'])}")
    if kinds and kinds[-1] != "recap":
        bad.append("the last scene must be a recap")
    extra = kinds[3:-1]
    if len(extra) < 2:
        bad.append('after "Additional info" there must be at least two scenes before the recap')
    if kinds.count("divider") != 1 or kinds.count("question") != 1 or kinds.count("answer") != 1:
        bad.append("exactly one question, one answer and one divider")
    if len(extra) > 4:
        bad.append('more than four scenes between "Additional info" and the recap')
    if not list(drawings(board)):
        bad.append("no animated drawing: the film needs at least one draw scene (or a figure with a drawing under it)")
    if "figure" not in kinds:
        warn.append("no figure scene: if the image library has a clear picture of this, show it with a pointer")
    for n, s in enumerate(sc):
        k, where = s["type"], f"scene {n + 1} ({s['type']})"
        marks = clean_say(s["say"])[1]
        used = []
        if k == "figure":
            img = resolve_image(s.get("image", ""), base)
            if not img or not img.exists():
                bad.append(f"{where}: picture not found: {s.get('image')}")
            if not s.get("cite"):
                bad.append(f"{where}: no \"cite\" (book, edition, figure number)")
            for m in s.get("marks", []):
                used.append(m.get("cue"))
                nums = [m.get(c) for c in ("x", "y", "x1", "y1", "x2", "y2") if c in m]
                if any(not isinstance(v, (int, float)) or not 0 <= v <= 1 for v in nums):
                    bad.append(f"{where}: a mark lies outside the picture (0..1)")
                used.append(m.get("until"))
                if m.get("kind") in ("trace", "area", "flow"):
                    pts = m.get("pts")
                    if not isinstance(pts, list) or len(pts) < 2 or any(not isinstance(q, list) or len(q) != 2 or any(not isinstance(v, (int, float)) or not 0 <= v <= 1 for v in q) for q in pts):
                        bad.append(f'{where}: a "{m["kind"]}" mark needs "pts": [[x, y], ...] inside the picture (0..1), two points at least')
                if len(m.get("label", "")) > 44:
                    bad.append(f"{where}: label \"{m['label']}\" is longer than 44 letters")
            if not s.get("marks"):
                warn.append(f"{where}: no marks; point at what the voice is talking about")
        if k == "draw" or (k == "figure" and s.get("draw")):
            d = s if k == "draw" else s["draw"]
            if "<svg" not in d.get("svg", ""):
                bad.append(f"{where}: no drawing (\"svg\")")
            if "<script" in d.get("svg", "").lower() or re.search(r"\son\w+\s*=", d.get("svg", "")):
                bad.append(f"{where}: a drawing may not contain scripts")
            if "<style" in d.get("svg", "").lower():
                bad.append(f"{where}: no <style> inside a drawing; use the ready classes and plain attributes")
            for m in re.finditer(r'href="lib:([^"]+)"', d.get("svg", "")):
                if not resolve_image("lib:" + m.group(1), base).exists():
                    bad.append(f"{where}: picture not found: lib:{m.group(1)}")
            if not d.get("steps"):
                bad.append(f"{where}: a drawing that never moves; give it \"steps\"")
            for st in d.get("steps", []):
                used.append(st.get("cue"))
                used.append(st.get("until"))
                if st.get("do") not in ("show", "hide", "draw", "to", "pulse", "flow", "cam", "beat", "spot", "note"):
                    bad.append(f"{where}: unknown step \"do\": {st.get('do')}")
        for key, lim, most in (("items", 150, 5), ("steps", 90, 5), ("lines", 130, 3)):
            if k == "draw" or (key == "steps" and k != "chain"):
                continue
            for it in s.get(key, []) if k != "compare" else []:
                if isinstance(it, dict):
                    used.append(it.get("cue"))
                if len(text_of(it)) > lim:
                    bad.append(f"{where}: \"{text_of(it)[:40]}...\" is longer than {lim} letters")
            if k != "compare" and len(s.get(key, [])) > most:
                bad.append(f"{where}: more than {most} {key}")
        if k == "compare":
            if len(s.get("sides", [])) != 2:
                bad.append(f"{where}: needs exactly two sides")
            for sd in s.get("sides", []):
                used.append(sd.get("cue"))
                if len(sd.get("lines", [])) > 3:
                    bad.append(f"{where}: a side has more than 3 lines")
        if k == "table":
            for r in s.get("rows", []):
                if isinstance(r, dict):
                    used.append(r.get("cue"))
            if len(s.get("rows", [])) > 6:
                bad.append(f"{where}: more than 6 rows")
        if k in ("number",):
            used.append(s.get("cue"))
        for c in used:
            if c and c not in marks:
                bad.append(f"{where}: cue \"{c}\" is not marked in its \"say\" as {{{c}}}")
        if s.get("title") and len(s["title"]) > 70:
            bad.append(f"{where}: the title is longer than 70 letters")
    if board.get("std", 0) >= 3:
        check_standard(board, bad, warn)
    if timing:
        d = timing["duration"]
        if d < 45 or d > 85:
            bad.append(f"the film is {d:.0f} s; it must be about a minute (50 to 75 s)")
        elif d < 50 or d > 75:
            warn.append(f"the film is {d:.0f} s; aim for 50 to 75 s")
        for n, (s, tm) in enumerate(zip(sc, timing["scenes"])):
            moving = len(s.get("marks", [])) >= 3 or len({st.get("cue") for st in s.get("steps", []) if isinstance(st, dict) and st.get("cue")}) >= 3
            if tm["a1"] - tm["a0"] > (27 if s["type"] in ("figure", "draw") and moving else 17):
                warn.append(f"scene {n + 1} ({s['type']}) lasts {tm['a1'] - tm['a0']:.0f} s on one screen; split it")
    return bad, warn


def find_lesson(published, lesson_id):
    for f in Path(published).glob("books/*/chapters/*.json"):
        for lesson in json.loads(f.read_text(encoding="utf-8")).get("lessons", []):
            if lesson["id"] == lesson_id:
                return lesson
    return None


def resolve_image(ref, base):
    """A picture is a file beside the storyboard, or "lib:<path>" inside the image library
    (a clone of b-ooksImages, named by the environment variable YOUTOP_IMAGES)."""
    if not ref:
        return None
    if ref.startswith("lib:"):
        lib = os.environ.get("YOUTOP_IMAGES")
        if not lib:
            fail("set YOUTOP_IMAGES to the folder of the image library (a clone of b-ooksImages)")
        return Path(lib) / ref[4:]
    return (base / ref).resolve()


def drawings(board):
    """Every drawing of a storyboard (a draw scene, or the drawing under a figure)."""
    for s in board["scenes"]:
        if s.get("type") == "draw":
            yield s
        elif s.get("type") == "figure" and s.get("draw"):
            yield s["draw"]


def inline_pictures(board, base, as_uri):
    """Turns the pictures of a storyboard (figures, and <image href="lib:..."> inside drawings)
    into addresses the player can load."""
    for s in board["scenes"]:
        if s["type"] == "figure":
            s["image"] = as_uri(resolve_image(s["image"], base))
    for d in drawings(board):
        d["svg"] = re.sub(r'href="((?:lib:)[^"]+)"', lambda m: 'href="' + as_uri(resolve_image(m.group(1), base)) + '"', d.get("svg", ""))


# ------------------------------------------------------------------ build

def prepare(path, published=None, need_voice=True):
    path = Path(path).resolve()
    board = load(path)
    build = path.parent / "build" / board["id"]
    build.mkdir(parents=True, exist_ok=True)
    bad, warn = check(board, path.parent, published)
    if bad:
        report(bad, warn)
        sys.exit(1)
    timing = voice(board, build)
    out = json.loads(json.dumps(board))
    inline_pictures(out, path.parent, lambda p: p.as_uri())
    (build / "board.json").write_text(json.dumps(out, ensure_ascii=False))
    return path, board, build, timing


def report(bad, warn):
    for b in bad:
        print("WRONG  " + b)
    for w in warn:
        print("note   " + w)


def node(build, *args):
    env = dict(os.environ, PATH=os.environ.get("PATH", "") + ":/opt/node22/bin")
    out = run(["node", str(HERE / "render.js"), str(build), *args], env=env)
    return json.loads(out.decode().strip().splitlines()[-1])


def cmd_preview(a):
    path, board, build, timing = prepare(a.board, a.published)
    res = node(build, "--preview")
    keys = json.loads((build / "keys.json").read_text())["keys"]
    from PIL import Image
    sheets, per = [], 3
    for i in range(0, len(keys), per):
        ims = [Image.open(build / "preview" / k["file"]).convert("RGB") for k in keys[i:i + per]]
        sheet = Image.new("RGB", (540 * per + 12 * (per - 1), 960), (40, 40, 40))
        for j, im in enumerate(ims):
            sheet.paste(im, (j * 552, 0))
        name = build / f"sheet-{i // per + 1}.png"
        sheet.save(name)
        sheets.append(name)
    bad, warn = check(board, path.parent, a.published, timing)
    bad += res["issues"]
    warn += res.get("layout", [])      # labels of a drawing that overlap or run off the screen
    (bad if board.get("std", 0) >= 3 else warn).extend(res.get("small", [])[: 99 if board.get("std", 0) >= 3 else 2])
    print(f"{board['id']}: {timing['duration']:.1f} s, {len(board['scenes'])} scenes")
    for n, (s, tm) in enumerate(zip(board["scenes"], timing["scenes"])):
        print(f"  {n + 1:>2} {s['type']:<9} {tm['a0']:5.1f} - {tm['a1']:5.1f} s")
    print("Look at these sheets (three moments on each, in order):")
    for s in sheets:
        print("  " + str(s))
    for i, k in enumerate(keys):
        print(f"  moment {i + 1:>2} at {k['t']:5.1f} s  {k['label']}")
    report(bad, warn)
    print("RESULT: " + ("WRONG - fix the lines marked WRONG and preview again" if bad else "ok"))
    sys.exit(1 if bad else 0)


def data_uri(path, mime):
    import base64
    return f"data:{mime};base64," + base64.b64encode(Path(path).read_bytes()).decode()


def picture_uri(path, width=1400):
    """A figure as a JPEG small enough to travel inside a page."""
    import io, base64
    from PIL import Image
    im = Image.open(path).convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=86, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


PAGE = """<title>{title}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@500;600&family=IBM+Plex+Sans:wght@400;500;600;700&family=IBM+Plex+Serif:ital,wght@0,400;0,500;0,600;1,400;1,500&display=swap">
<style>
{css}
:root {{ color-scheme: dark; }}
html, body {{ width: 100%; height: 100%; overflow: hidden; background: var(--ink); }}
body {{ box-sizing: border-box; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); }}
#fit {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
#go:focus-visible {{ outline: 3px solid #fff; outline-offset: 4px; }}
</style>
<div id="fit">
<div id="stage">
  <div id="bg"><div class="glow g1"></div><div class="glow g2"></div><div class="glow g3"></div><div class="grid"></div><div class="vig"></div></div>
  <div id="topic"><span class="dot"></span><span class="name"></span><span class="src"></span></div>
  <div id="scenes"></div>
  <div id="captions"></div>
  <div id="progress"><div class="bar"></div></div>
</div>
</div>
<script>{gsap}</script>
<script>window.DATA = {data};</script>
<script>
{js}
</script>
"""


def cmd_page(a):
    """One page that plays the film live, voice and all: to show the owner before it is in the app."""
    path, board, build, timing = prepare(a.board, a.published)
    out = json.loads(json.dumps(board))
    inline_pictures(out, path.parent, picture_uri)
    css = (HERE / "player" / "style.css").read_text(encoding="utf-8")
    css = re.sub(r"@font-face \{[^}]*\}\n?", "", css)
    data = json.dumps({"board": out, "timing": timing, "audio": data_uri(build / "voice.m4a", "audio/mp4")}, ensure_ascii=False).replace("</", "<\\/")
    gsap = "\n".join((HERE / "node_modules" / "gsap" / "dist" / f).read_text(encoding="utf-8").replace("</", "<\\/") for f in ("gsap.min.js", "MotionPathPlugin.min.js", "MorphSVGPlugin.min.js"))
    page = PAGE.format(title=a.title or board.get("title") or board["id"], css=css, data=data, gsap=gsap, js=(HERE / "player" / "player.js").read_text(encoding="utf-8"))
    dest = Path(a.out) if a.out else build / "page.html"
    dest.write_text(page, encoding="utf-8")
    print(f"{dest}  {dest.stat().st_size / 1e6:.2f} MB  {timing['duration']:.1f} s")


def bundle_bytes(board_path, published):
    """The file the app plays: the storyboard with its timings, its voice and its pictures inside."""
    path, board, build, timing = prepare(board_path, published)
    bad, warn = check(board, path.parent, published, timing)
    res = node(build, "--preview")
    bad += res["issues"]
    if board.get("std", 0) >= 3:
        bad += res.get("small", [])
    report(bad, warn)
    if bad:
        sys.exit(f"anim: {board['id']} not bundled; fix the lines marked WRONG")
    out = json.loads(json.dumps(board))
    # the frame the preview found for each drawing travels with the film: the phone shows exactly what was checked
    # here, and does not have to measure the drawings again
    for d, f in zip(drawings(out), res.get("fits", [])):
        if "view" not in d and d.get("fit") is not False:
            if f.get("to"):
                d["view"] = " ".join(f"{v:g}" for v in f["to"])
            else:
                d["fit"] = False
    inline_pictures(out, path.parent, lambda p: picture_uri(p, 1200))
    data = json.dumps({"v": 1, "board": out, "timing": timing, "audio": data_uri(build / "voice.m4a", "audio/mp4"), "autoplay": True},
                      ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return board, build, timing, data


def cmd_bundle(a):
    board, build, timing, data = bundle_bytes(a.board, a.published)
    dest = Path(a.out) if a.out else build / (board["id"] + ".anim")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    print(f"{dest}  {len(data) / 1e6:.2f} MB  {timing['duration']:.1f} s")


RAW = "https://raw.githubusercontent.com/blsmohamme972-lab/YouTop/content/"


def cmd_attach(a):
    """Puts Animations into an export of the published lessons (publish.py --export), ready for
    publish.py: each film as books/<book>/media/<lesson id>.anim, and the lesson pointing at it.
    A published file never changes under its name, so a film made again gets the next free name
    (<id>-b.anim, <id>-c.anim ...)."""
    folder = Path(a.folder).resolve()
    where = {}
    for f in folder.glob("books/*/chapters/*.json"):
        for lesson in json.loads(f.read_text(encoding="utf-8")).get("lessons", []):
            where[lesson["id"]] = f
    done = []
    for b in a.boards:
        board, build, timing, data = bundle_bytes(b, folder)
        f = where.get(board["id"])
        if f is None:
            fail(f'no published lesson "{board["id"]}" in {folder}')
        book = f.parent.parent.name
        media = f.parent.parent / "media"
        media.mkdir(exist_ok=True)
        for suffix in [""] + ["-" + c for c in "bcdefghijklmnopqrstuvwxyz"]:
            name = f"{board['id']}{suffix}.anim"
            r = subprocess.run(["curl", "-fsSL", "--retry", "2", RAW + f"books/{book}/media/{name}"], capture_output=True)
            if r.returncode != 0 or r.stdout == data:      # a free name, or this very film already published
                break
        (media / name).write_bytes(data)
        obj = json.loads(f.read_text(encoding="utf-8"))
        for lesson in obj["lessons"]:
            if lesson["id"] == board["id"]:
                lesson["animation"] = f"gh:books/{book}/media/{name}"
        f.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
        done.append(f"{board['id']}: {name}  {len(data) / 1e6:.2f} MB  {timing['duration']:.0f} s")
    print("\n".join(done))
    print(f"{len(done)} animations attached. Now: python3 tools/content/publish.py {folder} -m \"animations\"")


def cmd_check(a):
    path = Path(a.board).resolve()
    bad, warn = check(load(path), path.parent, a.published)
    report(bad, warn)
    print("RESULT: " + ("WRONG" if bad else "ok"))
    sys.exit(1 if bad else 0)


def cmd_render(a):
    path, board, build, timing = prepare(a.board, a.published)
    bad, warn = check(board, path.parent, a.published, timing)
    frames = build / "frames"
    res = node(build, "--frames", str(frames), "--fps", str(a.fps), "--workers", str(a.workers))
    bad += res["issues"]
    out = Path(a.out) if a.out else build / (board["id"] + ".mp4")
    run(["ffmpeg", "-v", "error", "-y", "-framerate", str(a.fps), "-i", str(frames / "f%05d.jpg"), "-i", str(build / "voice.m4a"),
         "-c:v", "libx264", "-preset", "slow", "-crf", str(a.crf), "-pix_fmt", "yuv420p", "-profile:v", "high", "-level", "4.1",
         "-vf", f"scale={a.width}:-2:flags=lanczos", "-g", str(a.fps * 3), "-movflags", "+faststart", "-c:a", "copy", "-shortest", str(out)])
    shutil.rmtree(frames, ignore_errors=True)
    report(bad, warn)
    print(f"{out}  {out.stat().st_size / 1e6:.1f} MB  {timing['duration']:.1f} s")
    sys.exit(1 if bad else 0)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    for name, fn in (("check", cmd_check), ("preview", cmd_preview), ("render", cmd_render), ("page", cmd_page), ("bundle", cmd_bundle)):
        s = sub.add_parser(name)
        s.add_argument("board")
        s.add_argument("--published", help="an export of the published lessons (publish.py --export), to check the answer against")
        s.set_defaults(fn=fn)
        if name == "bundle":
            s.add_argument("--out")
        if name == "page":
            s.add_argument("--out")
            s.add_argument("--title")
        if name == "render":
            s.add_argument("--out")
            s.add_argument("--fps", type=int, default=30)
            s.add_argument("--workers", type=int, default=3)
            s.add_argument("--crf", type=int, default=24)
            s.add_argument("--width", type=int, default=1080)
    s = sub.add_parser("attach")
    s.add_argument("folder", help="an export of the published lessons (publish.py --export)")
    s.add_argument("boards", nargs="+")
    s.set_defaults(fn=cmd_attach)
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
