#!/usr/bin/env python3
"""One formula, same face: reusable image recipe, by hand."""
import os
from pathlib import Path

LOCK = (
    '"Mara Venn, 34, oval face, straight dark brows, small scar through the\n'
    "left eyebrow, grey-green eyes, chin-length black bob with one silver\n"
    "streak at the front left, faint freckles across the nose; flat gouache\n"
    "illustration, visible dry-brush texture, muted teal-and-ochre palette,\n"
    'single soft window light from camera-left, gentle shadows, no text."'
)

SCENES = [
    "Mara Venn repairing a brass telescope on a rooftop\n"
    "   at dawn, canvas jacket + medium shot + quiet, determined.",
    "Mara Venn bargaining in a rainy night market,\n"
    "   yellow raincoat, holding a paper umbrella + close-up + wry, warm.",
    "Mara Venn asleep in a train seat, sketchbook open\n"
    "   on her lap + wide shot through the window + tender, still.",
]

CHECKS = [
    "Scar through the LEFT eyebrow, silver streak front-left?",
    "Same bob length and grey-green eyes as the reference?",
    "Gouache texture and teal-and-ochre palette, no palette creep?",
    "Light still soft, from camera-left, shadows gentle?",
    "Hands, text and watermark clean? If two boxes fail, regenerate\n"
    "    with the lock unchanged and only the scene slot edited.",
]


def recipe():
    lines = [
        "ONE FORMULA, SAME FACE - a reusable AI image recipe",
        "",
        "THE LOCK (paste verbatim into every prompt, never paraphrase):",
        LOCK,
        "",
        "TEMPLATE:",
        "[THE LOCK] + [SCENE: place, action, wardrobe] +",
        "[SHOT: framing and lens feel] + [MOOD: one adjective pair]",
        "Negative: different person, changed hairstyle, photorealistic,",
        "extra fingers, text, watermark, harsh flash, neon colours.",
        "",
        "THREE SCENES, SAME LOCK:",
    ]
    lines += [f"{i}. [THE LOCK] + {scene}" for i, scene in enumerate(SCENES, 1)]
    lines += ["", "QUALITY CHECKLIST (run on every generated image):"]
    lines += [f"[ ] {check}" for check in CHECKS]
    lines.append("")
    return "\n".join(lines)


def main():
    text = recipe()
    assert len(SCENES) == 3 and len(CHECKS) == 5
    for word in ("Mara Venn", "TEMPLATE", "CHECKLIST", "Negative"):
        assert word in text, word
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text, encoding="utf-8")
    print(text.splitlines()[0])


if __name__ == "__main__":
    main()
