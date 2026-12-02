---
name: youtop-animations
description: Make or fix a YouTop lesson's "Animation" (the third tab beside the story and the explanation, about one minute of English with animated drawings in step with a voice). Use whenever the owner asks for animations, animated explanations, "شرح انميشن", more of them for a range of lessons, or a correction to one.
---

# YouTop animations

An Animation is a storyboard (JSON) that the app plays with code and a voice file; it is never a
rendered video. The owner's rules, every scene type and how to draw are in
**`docs/animation-guide.md`: read it whole before writing one.** The model to copy is
`drafts/johns-hopkins-2016/anim/jh-q0178.json`. Where the work stands: `docs/status.md`.

## Once per session

    tools/anim/setup.sh <python with pip>          # GSAP and typefaces (npm), edge-tts and Pillow
    git clone --depth 1 https://github.com/blsmohamme972-lab/b-ooksImages <somewhere outside the repo>
    export YOUTOP_IMAGES=<that folder>
    python3 tools/content/publish.py --export <export folder>     # the published lessons, to read and to check against

## One lesson

1. Read the lesson in the export (its `quiz[0]`: question, options, answer, explanation).
2. Find the one idea to show and draw it as an animated drawing (`draw`): normal state, the change,
   its consequence. Search the library for a clear figure (`tools/anim/figs.py`) and LOOK at it.
3. Write `drafts/<book id>/anim/<lesson id>.json`: question, answer, "Additional info", two to four
   scenes, recap.
4. `python3 tools/anim/anim.py preview <file> --published <export folder>`; read every sheet it
   names; fix; repeat until `RESULT: ok` and every stage looks right. 50 to 75 seconds.
5. Have a second, independent agent check the medicine and the sheets before the owner sees it.

For many lessons at once, give each lesson to its own agent and each result to a reviewer.

## Publishing

    python3 tools/anim/anim.py attach <export folder> drafts/<book id>/anim/*.json
    python3 tools/content/publish.py <export folder> -m "animations for ..."

`attach` writes each film as `books/<book>/media/<lesson id>.anim` and points the lesson at it. A
film made again gets a new name by itself (`<id>-b.anim`), because a published file never changes
under its name. Then update `docs/status.md`.

## Changing how animations look or move

The player is `tools/anim/player/` (`player.js`, `style.css`). After changing it, run
`tools/anim/sync-app.sh` (copies it into the app's assets), preview a few storyboards, and build a
new APK: published `.anim` files hold only the storyboard, so every film takes the new look.

To show the owner a film before it is in the app: `anim.py page <file>` makes one live page;
publish it as an Artifact.
