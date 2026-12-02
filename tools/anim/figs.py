#!/usr/bin/env python3
"""Finds pictures for an Animation in the owner's image library (a clone of the repository
b-ooksImages; about 24,000 figures from cardiac, thoracic and vascular textbooks).

    export YOUTOP_IMAGES=/path/to/b-ooksImages
    python3 tools/anim/figs.py "artificial chordae" "neochord" [--book khonsari-safeguards] [--n 12]

Every query is tried; a figure whose caption holds all words of a query comes first. Each result
prints what a storyboard needs: "image": "lib:<file>" and "cite". Always LOOK at a picture before
using it (Read the file): captions describe a figure, they do not show whether it is clear.
"""
import argparse, json, os, re, sys
from pathlib import Path


def words(s):
    return re.findall(r"[a-z0-9]+", s.lower())


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("query", nargs="+")
    p.add_argument("--book", help="only this book (its slug, e.g. carpentier-reconstructive-valve)")
    p.add_argument("--n", type=int, default=12)
    a = p.parse_args()
    lib = os.environ.get("YOUTOP_IMAGES")
    if not lib or not Path(lib, "catalog").is_dir():
        sys.exit("set YOUTOP_IMAGES to a clone of b-ooksImages")
    lib = Path(lib)
    found = {}
    for cat in sorted(lib.glob("catalog/*.jsonl")):
        if a.book and cat.stem != a.book:
            continue
        for line in cat.read_text(encoding="utf-8").splitlines():
            try:
                r = json.loads(line)
            except ValueError:
                continue
            cap, ctx = set(words(r.get("caption", ""))), set(words(r.get("context", "")))
            best = 0
            for q in a.query:
                qw = words(q)
                if not qw:
                    continue
                in_cap, in_ctx = sum(w in cap for w in qw), sum(w in ctx for w in qw)
                score = 3 * in_cap / len(qw) + in_ctx / len(qw) + (2 if in_cap == len(qw) else 0)
                if q.lower() in r.get("caption", "").lower():
                    score += 2
                best = max(best, score)
            if best >= 2 and (lib / r["file"]).exists():
                found[r["id"]] = (best, r)
    rows = sorted(found.values(), key=lambda x: -x[0])[: a.n]
    if not rows:
        print("nothing found; try other words (the catalogue is searched by caption and nearby text)")
    for score, r in rows:
        src = r.get("source", {})
        cite = src.get("book", "") + (", Fig. " + r["figure"] if r.get("figure") else "")
        print(f"{score:4.1f}  lib:{r['file']}")
        print(f"      file: {lib / r['file']}")
        print(f"      cite: {cite}")
        print(f"      tags: {', '.join(r.get('tags', []))}")
        print(f"      caption: {r.get('caption', '')[:260]}")


if __name__ == "__main__":
    main()
