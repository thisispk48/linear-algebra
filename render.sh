#!/usr/bin/env zsh
#
# render.sh — render one concept and keep ONLY the final .mp4.
#
# Everything Manim writes under media/ besides the finished video (the
# partial-movie cache, LaTeX/Text/image caches, orphaned scene folders) is
# disposable scratch, so this wrapper deletes it after a successful render.
# That keeps the repo footprint flat no matter how many concepts we add.
#
# Usage:
#   ./render.sh src/concepts/01_vectors.py Vectors          # quality from manim.cfg
#   ./render.sh src/concepts/01_vectors.py Vectors -ql      # override quality / pass extra flags
#
# The output name is derived automatically from the file prefix, e.g.
# src/concepts/01_vectors.py  ->  media/videos/01_vectors.mp4
#
set -euo pipefail

if [[ $# -lt 1 ]]; then
  print -u2 "usage: ./render.sh <path/to/concept.py> [SceneClass] [extra manim flags...]"
  exit 1
fi

file="$1"; shift
base="${file:t}"          # basename, e.g. 01_vectors.py
name="${base%.py}"        # strip extension, e.g. 01_vectors

PYTHONPATH=. python3 -m manim -o "$name" "$file" "$@"

# Prune all caches; keep only the rendered videos.
rm -rf media/videos/partial_movie_files media/Tex media/texts media/images

print "kept: media/videos/${name}.mp4"
