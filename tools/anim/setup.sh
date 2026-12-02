#!/bin/sh
# Once per machine: what tools/anim/anim.py needs.
#   - the GSAP library and the IBM Plex typefaces for the player (npm, into tools/anim/node_modules)
#   - edge-tts (the voice) and Pillow, into the Python environment given as $1 (default: python3)
# It also needs node with playwright and a Chromium, and ffmpeg; cloud sessions have them.
set -e
cd "$(dirname "$0")"
PATH="$PATH:/opt/node22/bin" npm install --no-audit --no-fund
"${1:-python3}" -m pip install -q edge-tts pillow
echo "ready: python3 tools/anim/anim.py preview <storyboard.json>"
