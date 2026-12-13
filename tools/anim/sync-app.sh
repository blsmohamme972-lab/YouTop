#!/bin/sh
# Copies the animation player into the app (app/src/main/assets/anim), so the Animation tab plays
# storyboards with exactly the code the tool previews them with. Run it after any change under
# tools/anim/player, then build the app. Needs `npm install` done in tools/anim (setup.sh).
set -e
cd "$(dirname "$0")"
OUT=../../app/src/main/assets/anim
rm -rf "$OUT"
mkdir -p "$OUT/fonts"
cp player/app.html player/player.js "$OUT/"
cp node_modules/gsap/dist/gsap.min.js node_modules/gsap/dist/MotionPathPlugin.min.js node_modules/gsap/dist/MorphSVGPlugin.min.js "$OUT/"
# the typefaces the stylesheet names, and the stylesheet pointing at their copies
grep -o 'node_modules/@fontsource/[^"]*\.woff2' player/style.css | sort -u | while read f; do cp "$f" "$OUT/fonts/"; done
sed -E 's#\.\./node_modules/@fontsource/[a-z-]+/files/#fonts/#g' player/style.css > "$OUT/style.css"
ls "$OUT" "$OUT/fonts" | wc -l
du -sh "$OUT"
