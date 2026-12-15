#!/usr/bin/env python3
"""One formula, same face image recipe"""
import os
from pathlib import Path

entry_text = 'ONE FORMULA, SAME FACE - a reusable AI image recipe\n\nTHE LOCK (paste verbatim into every prompt, never paraphrase):\n"Mara Venn, 34, oval face, straight dark brows, small scar through the\nleft eyebrow, grey-green eyes, chin-length black bob with one silver\nstreak at the front left, faint freckles across the nose; flat gouache\nillustration, visible dry-brush texture, muted teal-and-ochre palette,\nsingle soft window light from camera-left, gentle shadows, no text."\n\nTEMPLATE:\n[THE LOCK] + [SCENE: place, action, wardrobe] +\n[SHOT: framing and lens feel] + [MOOD: one adjective pair]\nNegative: different person, changed hairstyle, photorealistic,\nextra fingers, text, watermark, harsh flash, neon colours.\n\nTHREE SCENES, SAME LOCK:\n1. [THE LOCK] + Mara Venn repairing a brass telescope on a rooftop\n   at dawn, canvas jacket + medium shot + quiet, determined.\n2. [THE LOCK] + Mara Venn bargaining in a rainy night market,\n   yellow raincoat, holding a paper umbrella + close-up + wry, warm.\n3. [THE LOCK] + Mara Venn asleep in a train seat, sketchbook open\n   on her lap + wide shot through the window + tender, still.\n\nQUALITY CHECKLIST (run on every generated image):\n[ ] Scar through the LEFT eyebrow, silver streak front-left?\n[ ] Same bob length and grey-green eyes as the reference?\n[ ] Gouache texture and teal-and-ochre palette, no palette creep?\n[ ] Light still soft, from camera-left, shadows gentle?\n[ ] Hands, text and watermark clean? If two boxes fail, regenerate\n    with the lock unchanged and only the scene slot edited.\n'
assert 'Mara Venn' in entry_text, 'must mention Mara Venn'
assert 'TEMPLATE' in entry_text, 'must mention TEMPLATE'
assert 'CHECKLIST' in entry_text, 'must mention CHECKLIST'
assert 'Negative' in entry_text, 'must mention Negative'
out_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_folder.mkdir(parents=True, exist_ok=True)
(out_folder / "entry.txt").write_text(entry_text, encoding="utf-8")
print(entry_text.splitlines()[0])
