# Animations — how a lesson's third tab is made

Beside «القصة» and «Explain» a lesson can have a third tab, **Animation**: about one minute in
English that explains the question and its answer with drawings that move exactly when the voice
speaks. The owner asked for it on 2026-12-02 and set these rules:

1. **It is code and a voice, never a rendered video.** The app plays a storyboard (a JSON file)
   with `tools/anim/player/`, driven by the sound file's clock.
2. **The order is fixed.** First the question and the right answer, said plainly. Then the voice
   says **"Additional info"**. Then the rest.
3. **Real animation.** Precise drawings that make the idea easy: things that tear, close, flow,
   narrow, shorten. A film of text cards alone is not what was asked for.
4. **Pictures from the owner's library** (`b-ooksImages`, about 24,000 textbook figures) are used
   where they help, with a pointer, rings and labels on them; a drawing can sit under a picture or
   anywhere it fits.
5. About **one minute** (50 to 75 seconds), elegant, easy to follow.

The model to copy is `drafts/johns-hopkins-2016/anim/jh-q0178.json`. Read it before writing one.

## The work, step by step

    export YOUTOP_IMAGES=/path/to/b-ooksImages        # a clone of the image library
    PY=/path/to/venv/bin/python                         # has edge-tts and Pillow (tools/anim/setup.sh)

    $PY tools/anim/figs.py "words" "other words"        # find pictures; then LOOK at each (Read the file)
    $PY tools/anim/anim.py preview drafts/<book>/anim/<lesson id>.json --published <export>
    # ... look at every sheet it names, fix, preview again, until RESULT: ok and it looks right
    $PY tools/anim/anim.py page drafts/<book>/anim/<lesson id>.json   # one live page, to show the owner

`--published` is a folder made by `tools/content/publish.py --export`; with it the preview checks
that the film's answer is the lesson's answer.

1. **Read the lesson**: its question, options, answer and explanation.
2. **Find the one idea.** What must the owner see to never miss this question again? That becomes
   the drawing. Then two or three more facts worth knowing (why the other options are wrong, a
   number, a classification, the next step).
3. **Look for a picture** of the anatomy or operation with `figs.py`. Open every candidate. The
   catalogue's captions are sometimes attached to the wrong file, so use a picture only when what
   you see matches its caption, and it is sharp and simple. No fitting picture is fine: draw.
4. **Write the storyboard**, preview it, **look at the sheets**, and fix what you see. Nobody else
   checks that a pointer sits on the right structure or that two labels do not collide.
5. Keep facts to what a standard textbook says. If you are not sure of a number, leave it out.

## The storyboard

    {
      "id": "jh-q0178",                       the lesson's id; the file is named <id>.json
      "topic": "Mitral valve repair",         top left of the screen, 2-4 words
      "source": "Johns Hopkins · Q36.3",      top right
      "scenes": [ ... ]
    }

Every scene has `"type"`, `"say"` (what the voice says) and what the screen shows.

**Cues.** A name in braces inside `say` marks an instant: `"... pulls the leaflet {down}down into
the ventricle"`. Give the thing that must appear then `"cue": "down"`. The mark is not spoken. Put
it just before the word that names the thing. Things without a cue arrive with the sentences, in
order. Captions under the picture are made from `say` by themselves, so write `say` as it should be
read: "PTFE", "30%", "5 cm" are spoken correctly; avoid symbols such as "→", "≥", "/".

**Marks in text**: `**amber**` for the key words, `{+green+}` for good, `{-red-}` for bad.

The film must be, in this order:

| # | type | |
|---|---|---|
| 1 | `question` | the question |
| 2 | `answer` | the options, the right one lit, then the answer as one plain sentence |
| 3 | `divider` | says "Additional info." |
| 4… | two to four of `draw`, `figure`, `chain`, `compare`, `points`, `whynot`, `number`, `table` | at least one `draw` |
| last | `recap` | one or two lines to take home, and the answer again |

### question

    {"type": "question",
     "say": "A 62-year-old man has ... What is the next step?",
     "text": "Papillary muscle rupture after an inferior MI, with **two-vessel disease**.",
     "facts": ["62-year-old man", "EF 30%"],          optional, up to 6 short chips for a case
     "ask": "What is the best operation?"}             optional, the question itself in amber

A short question goes whole into `text`. A long case is cut to its deciding facts: `text` (at most
300 letters) plus `facts`, and `ask`. `say` tells it in one or two sentences; do not read a long
case word for word. An `ask` appears at the cue `{ask}`.

### answer

    {"type": "answer",
     "say": "The correct answer is {reveal}C: excessive tension when tying. {state}Never tie an artificial chord too tight.",
     "options": ["...", "...", "...", "...", "..."],     all of the lesson's options, in its order
     "correct": 2,                                        index from 0; a list when several are right
     "statement": "Never tie artificial chordae under **excessive tension**."}

Both cues are required: at `{reveal}` the right option lights up, at `{state}` the others fold
away and the statement appears. Options may be shortened (at most 90 letters) but never changed in
meaning. The statement is the answer as a sentence that is true on its own, at most 120 letters.

### divider

    {"type": "divider", "say": "Additional info."}

### draw — the animated drawing (the heart of the film)

    {"type": "draw",
     "title": "Why tension matters",
     "say": "... {n}Normally both leaflets meet. {r}When a chord tears ... {j}blood leaks back ...",
     "svg": "<svg viewBox=\"60 40 880 810\"> ... </svg>",
     "hidden": ["#neo", "#l-leak"],
     "steps": [
       {"cue": "n", "do": "show", "target": "#meet", "pop": true, "note": "Normal: both leaflets meet."},
       {"cue": "r", "do": "hide", "target": "#c-edge", "dur": 0.2},
       {"do": "to", "target": "#post", "to": {"attr": {"d": "M690 330 C650 300 590 268 545 258"}}, "dur": 0.9},
       {"cue": "j", "do": "flow", "path": "#jet1", "until": "fix", "count": 7, "dur": 1.3}
     ]}

You draw the SVG yourself, for this lesson. A step without `cue` happens together with the step
before it; `"at": 0.8` delays it by that many seconds.

| `do` | what it does | fields |
|---|---|---|
| `show` | fades the target in | `pop` (springs in), `dur`, `stagger`, `opacity` |
| `hide` | fades it out | `dur` |
| `draw` | draws a line, path or outline along its length | `dur`, `stagger` |
| `to` | changes it smoothly: `to` holds GSAP properties: `x`, `y`, `scale`, `rotation`, `opacity`, `fill`, `stroke`, `transformOrigin`, and `attr` for SVG attributes (`d`, `x2`, `y2`, `r`, `cx`, `width`, `points` …) | `dur`, `ease`, `repeat`, `yoyo` |
| `pulse` | grows and shrinks to draw the eye | `times`, `scale` |
| `flow` | drops that run along `path` again and again: blood, air, current | `until` (a cue) or the scene's end, `count`, `dur` (one trip), `r`, `color` |

`note` on a step puts a sentence under the drawing until the next note. Anything a step shows or
draws first starts hidden by itself; list in `hidden` what else must start hidden.

**Changing a shape** (a leaflet that prolapses, a vessel that narrows): give the path its new `d`
with `to` → `attr`. The old and new `d` must have the same commands in the same order (the same
count of `M`, `C`, `L` …), only other numbers. Anything attached to it (a chord's end, a label)
must move in the same step with its own `to`.

**How to draw** (so every film looks made by one hand):

- `viewBox` about 900 wide and 700 to 900 high. Fill it: the drawing should use most of the box.
  Keep 20 units free at every edge. No `width`, `height`, `<style>`, `<script>` or events.
- Dark page: never a white background. Use the ready classes, which carry the colours:
  - shapes: `muscle`, `muscle-dark`, `wall`, `cavity`, `tissue`, `metal`, `panel` (a quiet box),
    `red`, `blue` (fills)
  - lines: `line` (white outline), `thin`, `lead` (dotted leader to a label), `guide` (dashed
    reference), `leaflet`, `chord`, `suture` (green thread), `artery`, `vein`, `graft` (thick
    tubes), `axis`, `curve` (graphs)
  - tones for lines or text: `hl` (amber), `good`, `bad`, `sky`
  - text: plain `<text>` is a 34-unit label; `class="s"` small and soft, `class="big"`,
    `class="mono"` for spaced capitals such as LEFT ATRIUM. A label of two lines uses `<tspan>`.
  - other colours by plain attributes (`fill="#3A1820"`), chosen dark and warm.
- Labels: short (one to three words), never over the thing they name, never over each other, with
  a `lead` line to their target. Labels that belong to one stage go in a `<g id="l-...">` that a
  step shows and hides. Check every stage on the sheets: a label that fitted in stage 1 may sit on
  a leaflet that moved in stage 3.
- **Be anatomically right.** Left and right, above and below, what attaches to what, which way
  blood runs. A simple schematic that is right beats a detailed one that is wrong. Draw only what
  the idea needs.
- Make it **move to explain**: show the normal state, then the change the question is about, then
  its consequence. Three to six stages. Use `flow` for anything that runs (blood, a leak, a
  shunt, air), shape changes for anything that deforms, `draw` for anything the surgeon adds
  (a suture, a graft, an incision), colour for good and bad.
- Graphs (pressure tracings, survival, a loop) are drawings too: `axis`, `guide`, `curve`, drawn
  with `draw`, a moving dot with `to`.
- A book picture may be put inside a drawing: `<image href="lib:images/<book>/<file>.jpg" x= y=
  width= height=/>`; then the drawing's parts can sit beside, under or on it.

### figure — a picture from the library, with a pointer

    {"type": "figure",
     "title": "The artificial chord",
     "say": "... {zoom}A new chord of {neo}PTFE suture, anchored in the {anchor}papillary muscle ...",
     "image": "lib:images/kirklin-5e/fig-11.12.jpg",
     "cite": "Kirklin/Barratt-Boyes Cardiac Surgery, Fig. 11.12",
     "crop": {"x": 0, "y": 0, "w": 0.5, "h": 1},        optional: show only this part
     "marks": [
       {"cue": "zoom", "kind": "zoom", "x": 0.495, "y": 0.285, "scale": 2.25},
       {"cue": "neo", "kind": "ring", "x": 0.478, "y": 0.29, "r": 0.03, "label": "PTFE neochord", "tone": "good"},
       {"cue": "anchor", "kind": "pointer", "x": 0.452, "y": 0.385, "label": "Anchored in papillary muscle"}
     ],
     "draw": {"svg": "...", "steps": [...]}}             optional: an animated drawing under the picture

Positions are fractions of the **whole** picture: x from its left edge (0) to its right (1), y from
the top (0) to the bottom (1); `r` and `w` are fractions of its width, `h` of its height.

| `kind` | | fields |
|---|---|---|
| `pointer` | a glowing dot that travels from mark to mark | `x`, `y` |
| `ring` | a circle drawn round something | `x`, `y`, `r` |
| `box` | a rectangle | `x`, `y` (top left), `w`, `h` |
| `arrow` | an arrow from 1 to 2 | `x1`, `y1`, `x2`, `y2` |
| `spot` | darkens everything but a circle | `x`, `y`, `r` |
| `zoom` | moves closer to a point | `x`, `y`, `scale` (at most 2.5; small pictures blur) |

Every mark may have `label` (at most 44 letters), `side` (`left`, `right`, `top`, `bottom`: where
the label goes when the automatic place is poor), `tone`, `note` (a sentence under the picture) and
`keep` (stay when the next mark comes; otherwise a mark leaves then). `cite` is required: the
book's name and the figure number.

### the plain scenes

    {"type": "chain", "title": "...", "say": "...",          cause → effect, top to bottom
     "steps": [{"cue": "a", "text": "Chord tied **too tight**", "tone": "hl"},
               {"cue": "b", "text": "Leaflet pulled down", "sub": "optional small line"},
               {"cue": "c", "text": "{-Regurgitation persists-}", "tone": "bad"}]}       at most 5

    {"type": "compare", "title": "...", "say": "...",        two things side by side
     "sides": [{"cue": "a", "title": "Too tight", "tone": "bad", "lines": ["...", "..."]},
               {"cue": "b", "title": "Right length", "tone": "good", "lines": ["..."]}]}   at most 3 lines each

    {"type": "points", "title": "...", "say": "...",         up to 5 numbered facts
     "items": [{"cue": "a", "text": "Match a healthy neighbour", "sub": "optional"},
               {"cue": "b", "text": "PTFE is slippery", "tone": "bad", "icon": "alert"}]}  icon: check, cross, alert

    {"type": "whynot", "say": "...",                         why the other options are wrong
     "items": [{"cue": "a", "option": 0, "why": "Several chords are often used"}]}   option = index in the answer's options

    {"type": "number", "title": "...", "say": "...", "cue": "n",
     "value": "72", "unit": "hours", "prefix": "<", "caption": "...", "sub": "..."}

    {"type": "table", "title": "...", "say": "...",
     "head": ["Class", "Finding"], "rows": [["I", "..."], {"cells": ["II", "..."], "cue": "b", "hi": true}]}   at most 6 rows

    {"type": "recap", "say": "Take home. {a}... {b}... {answer}never too tight.",
     "lines": [{"cue": "a", "text": "A new chord restores the leaflet's **natural height**"}],   at most 3
     "answer": "C · Avoid **excessive tension** when tying artificial chordae"}

Use the plain scenes sparingly: one or two a film. Each screen should hold little: a title of a few
words, lines of a few words. The voice carries the sentence; the screen carries the key words.

## The plate look (from `jh-q0239` on)

The owner asked (2026-12-03) for the next fifty in the best fitting style of their style library,
`blsmohamme972-lab/lemo-opuscar`, and to use the design guidance of `anthropics/skills`
(`frontend-design`). The style chosen is **Color-Coded Mechanism** ("coloured like an anatomy
plate"): a pale flat ground, one flat colour for each system with an outline in a darker shade of
the same colour, one accent for the part the film is about, labels that grow out of the part on a
thin leader, a figure line in spaced capitals. A storyboard takes it with **`"look": "plate"`** at
its top (`sb.py` writes it by default); films without it keep the dark page. It needs app 2.9.2 or
newer. Everything above still holds; what changes when you draw:

- The ground is pale: write dark text. Never `fill="#fff"` text on the ground; white text only on a
  filled shape (`style="fill:#FBF9F4"`).
- **Colour is the structure.** Give every part the class of its system and keep the same meaning
  through the film: `muscle`, `wall`, `cavity`, `artery`, `vein` for anatomy; `sysA` (warm yellow),
  `sysB` (grey green), `sysC` (grey violet) for three things to tell apart (donor and recipient,
  drug and target, three risk factors); `neutral` for whatever is not being discussed; `accent`
  (red-orange) for the one part the film is about, at its moment. Lines in those colours:
  `ln-neutral`, `ln-sysA`, `ln-sysB`, `ln-sysC`, `ln-accent` (give `stroke-width`).
- A part changes by being **dyed**, not faded in whole: `to(target, fill="#E8472A", stroke="#8E2B1A")`.
- A cut face is hatched: `fill="url(#hatch)"` (or `#hatch-accent`). `shade` laid over a solid is
  its darker side.
- A label has a `lead` (a thin solid line here) that starts in a `dot` on the part:
  `<circle class="dot" r="6"/>`. One or two labels a stage; the rest of the plate stays quiet.
- In the plain scenes the rows sit on hairlines, like the legend of a plate, and a drawing or a book
  picture is numbered by itself ("Fig. 1"). Write notes as sentences: "1. The heart is explanted."
- Moving a thing that has a `transform` attribute: `x` and `y` in `to` are then absolute positions,
  and a `rotate(...)` in that attribute breaks the move. Draw it turned instead.
- `src/parts.py` has shared parts (a field of myocardium, scattered cells, an antibody).

## What the preview tells you

`preview` makes the voice, lays the film out and saves sheets of three moments each (the end of
every scene, every mark of a figure, every stage of a drawing). It prints `WRONG` lines, which must
all be fixed, and notes. Then look at every sheet and ask:

- Is each drawing right, and does each stage show what the voice says at that moment?
- Does every pointer, ring and label sit on the structure it names?
- Does any text overlap, run out of its box, or become too small to read on a phone?
- Is the film 50 to 75 seconds? Too long: cut words from `say`, not speed.

## Where it goes

Storyboards are kept in `drafts/<book id>/anim/<lesson id>.json`. Publishing them with the lessons
and playing them in the app is described in `docs/status.md` (the Animation section).

## Drawings that look professional (the owner's correction, 2026-12-03)

The owner rejected drawings made of plain ellipses, boxes and flat strokes ("الرسم ليس احترافي"). A drawing must look like a plate
from an anatomy atlas. `drafts/johns-hopkins-2016/anim/src/atlas.py` holds the kit; use it and add to it:

- `cel(d, cls, ident, hatch=)`: a closed shape with its own-colour outline and a darker rim on the lower right (two-tone
  shading). `hatch=True` marks a cut face. `tube(d, width, kind, ident)`: a vessel with outline, body and shaded side
  (`art`, `ven`, `neu`, `gold`). `ground(cx, cy, rx)`: the one soft shadow under the object. Start a drawing with `DEFS`.
- Ready anatomy: `heart()` (frontal section: four chambers, valves, chords, papillary muscles, great vessels, every part with
  an id), `short_axis()` (ventricles cut across; morph `#cav` with `ring(*SAX, r, rt)`), `kidney()`, `skin()`,
  `valve_frame()` + `occluder(kind)` + `plume()` (mechanical valves and their jets).
  `heart("tof")` and `heart("repaired")` (tetralogy of Fallot before and after repair; `RV_DIL`, `VENT_DIL` to dilate the
  right ventricle), `conduction()` (sinus node, AV node, His bundle and branches, laid over `heart()`), `arteriole()` (a small
  artery cut across; morph `#lumen` and `#endo` with `ring`), `mapcas()` (lungs, descending aorta, collaterals, small true
  pulmonary arteries) and `embryo()` (foregut, lung buds, splanchnic plexus, sixth arch).
- **Since `jh-q0329` the kit draws with volume** (the owner asked again for better drawing). Prefer these to `cel`:
  `tube(d, width, kind, ident, cap=)` is a lit cylinder (parts `.dk`, `.body`, `.hi`; dye all three); `cut(x, y, width, angle, kind)`
  is the cut end of a vessel with its lumen; `vol(d, kind, ident)` is a closed shape shaded from the upper left (morph
  `"#id path"`); `artery(d, width, kind, ident)` is a small surface vessel; `gloss(d)` a highlight. Kinds (the palette `PAL`):
  `art ven neu mus gold atr lung tis fat mix liver bone graft steel`.
- More ready anatomy: `ext(kind, cor=, pa=, veins=, front=, back=, glenn=)`, the whole heart from the front with its great
  vessels and coronaries (`"normal"`, `"tga"`, `"pavsd"`, `"truncus"`, `"bare"`; `front`/`back` take your own vessels, `glenn=True`
  sews the superior vena cava to the pulmonary artery); `heart("paivs")`, `heart("dorv")`, `heart("hlhs")`; `ps_outflow()`
  (pulmonary valve and trunk cut lengthwise, shapes in `PSV`); `root()` (aortic root cut lengthwise: `root_d`, `cusp_d` with
  `closed`, `open`, `leak`, `prolapse`), `root_top()` (the same from above), `wall3()` (a hollow organ in section), `coarct()`
  (the arch with a narrowing `#co` and the duct), `person()` (a figure to move).
  To show what lies behind the heart, fade its front parts (`to("#vent, #raa, #laa, #ra, #pa, #gl", opacity=0.16)`), as in `l/347.py`.
- The drawing's viewBox should be about 1030 by 900 (a little wider than tall). A wider one makes everything small. Labels go
  in a column left of the drawing; a big status line at the top left or the bottom left, never over a vessel.
- One svg may serve two scenes: `save()` renames mask and gradient ids for each scene.
- `inset(drawing, box, at, scale)` shows one part of a drawing enlarged and returns a function that takes a point of the
  drawing to the page; `tr(path, T)` takes a whole path through it (for flows and labels).
- A shaded shape is several paths: morph all of them (`to("#lad path", attr={"d": ...})`), dye the body only
  (`"#lad .body"`). A group that must grow or shrink is scaled whole (`svgOrigin`).
- The subject fills most of the width; one primary label; labels in clear space with a dot and a leader.
- Look at a new drawing alone at full size before animating it (a page with `style.css`, class `look-plate`, and the svg).

## Offline narration and playback checks

For an English storyboard with a local voice, install the optional alignment package in your Python
environment and point `YOUTOP_PIPER` to an aligned Piper ONNX voice. The matching `.onnx.json` belongs
beside the model. The first December 17 SESATS 13 set used `en_US-ryan-high`. The existing voice service
remains the default when neither local voice is selected.

```sh
python3 -m pip install 'piper-tts[alignment]==1.9.2'
export YOUTOP_PIPER=/path/to/en_US-ryan-high.onnx
python3 drafts/johns-hopkins-2016/anim/src/run.py sesat:287
```

Set `YOUTOP_IMAGES` and `YOUTOP_EXPORT` as for other lessons. The optional `YOUTOP_PIPER_LENGTH`
sets the speech length scale (default 1.11). Keep a given voice and scale through preview and attach.
Each sentence is synthesized locally. The builder maps its phoneme durations onto the original
words so captions, reveals and path motion use the same clock. Spell out numbers and abbreviations
in the narration. A missing model or missing alignment stops the build.

### Continuous scene narration

The second December 17 set (Q309–326, ten selected cases) uses a local Kokoro v1.0 voice.
One model call speaks a whole scene. The same inference supplies the alignment for the drawings
and captions. The app receives ordinary AAC audio and timestamps in its existing animation format.

Download the full-precision `kokoro-v1.0.onnx` and `voices-v1.0.bin` from the
[Kokoro ONNX model release](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0).
Keep both outside the checkout. After the usual setup, make a separate copy that exposes
the duration predictor. The destination must be a new file beside the voice bank.

```sh
python3 -m pip install kokoro-onnx==0.6.1 misaki==0.9.4 onnx phonemizer espeakng-loader
cd /path/to/YouTop
python3 tools/anim/kokoro_voice.py /path/to/voices/kokoro-v1.0.onnx /path/to/voices/timed.onnx
export YOUTOP_KOKORO=/path/to/voices/timed.onnx
python3 drafts/johns-hopkins-2016/anim/src/run.py sesat:309
```

Keep `YOUTOP_KOKORO` set through attachment. It takes precedence over `YOUTOP_PIPER`.
The default speed for this set is 0.925. Change it with `YOUTOP_KOKORO_SPEED` and recheck the
timing. Model files stay local. Pronunciation overrides live in `tools/anim/kokoro_voice.py`.
Use plain English, write out numbers and abbreviations, and split scenes that exceed the
510-symbol input limit. Recheck every pronunciation change against the sound and captions.

The second set uses figures from the usual image library. Q326 also reads the existing monitor
image at `.content/books/sesat-13/media/figure-q0326.png`. Include that path in the content
worktree if it is sparse. View the waveform marks before attaching.

### Playback checks

After attaching a batch, check the bundles with Playwright and an AAC-capable Chromium.

```sh
node tools/anim/check-app.js "$YOUTOP_EXPORT"/books/sesat-13/media/*.anim
```

The check loads the app's own `app.html`, player and fonts, serves each bundle as `data.json` locally,
samples labels during motion at two phone sizes and exercises playback through the app bridge.
Keep reviewing the preview sheets for anatomical detail and pointer placement.
