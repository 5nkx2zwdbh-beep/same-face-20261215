#!/usr/bin/env python3
"""One formula, same face image recipe"""
import os
from pathlib import Path

entry_text = """ONE FORMULA, SAME FACE - a reusable AI image recipe

THE LOCK (paste verbatim into every prompt, never paraphrase):
"Mara Venn, 34, oval face, straight dark brows, small scar through the
left eyebrow, grey-green eyes, chin-length black bob with one silver
streak at the front left, faint freckles across the nose; flat gouache
illustration, visible dry-brush texture, muted teal-and-ochre palette,
single soft window light from camera-left, gentle shadows, no text."

TEMPLATE:
[THE LOCK] + [SCENE: place, action, wardrobe] +
[SHOT: framing and lens feel] + [MOOD: one adjective pair]
Negative: different person, changed hairstyle, photorealistic,
extra fingers, text, watermark, harsh flash, neon colours.

THREE SCENES, SAME LOCK:
1. [THE LOCK] + Mara Venn repairing a brass telescope on a rooftop
   at dawn, canvas jacket + medium shot + quiet, determined.
2. [THE LOCK] + Mara Venn bargaining in a rainy night market,
   yellow raincoat, holding a paper umbrella + close-up + wry, warm.
3. [THE LOCK] + Mara Venn asleep in a train seat, sketchbook open
   on her lap + wide shot through the window + tender, still.

QUALITY CHECKLIST (run on every generated image):
[ ] Scar through the LEFT eyebrow, silver streak front-left?
[ ] Same bob length and grey-green eyes as the reference?
[ ] Gouache texture and teal-and-ochre palette, no palette creep?
[ ] Light still soft, from camera-left, shadows gentle?
[ ] Hands, text and watermark clean? If two boxes fail, regenerate
    with the lock unchanged and only the scene slot edited.
"""
assert 'Mara Venn' in entry_text, 'must mention Mara Venn'
assert 'TEMPLATE' in entry_text, 'must mention TEMPLATE'
assert 'CHECKLIST' in entry_text, 'must mention CHECKLIST'
assert 'Negative' in entry_text, 'must mention Negative'
out_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_folder.mkdir(parents=True, exist_ok=True)
(out_folder / "entry.txt").write_text(entry_text, encoding="utf-8")
print(entry_text.splitlines()[0])
# Revised: lock, template and checklist all present.
