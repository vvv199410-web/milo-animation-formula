"""Scene-Locked: The Milo Animation Formula — write it to /output/entry.txt.

The formula locks four things so AI animation of Milo the Orange Cat
and the Rain Lantern holds scene after scene: the character, the prop,
the sound, and the visual style — plus a per-scene check that sends any
drifting scene back for regeneration instead of editing the formula.
"""

import os

ENTRY = (
    "THE MILO FORMULA - paste verbatim at the top of every scene prompt. CHARACTER LOCK: Milo, orange tabby, amber stripes, white chest and left-front sock paw, green eyes, torn right ear tip, red collar with brass bell; proportions and fur pattern never change. PROP LOCK: the Rain Lantern - round paper lantern, warm 2700K glow, black bamboo ribs, blue tassel; lit whenever it rains, always carried in Milo's mouth by its top ring. SOUND LOCK: Milo's meow is the same sampled two-note 'mi-ow'; rain is soft vinyl-crackle patter; the lantern hums at a faint 120Hz under dialogue. VISUAL LOCK: 2D hand-painted watercolor, 24fps, palette of indigo night plus lantern amber; camera at Milo's eye level; no source may relight Milo except the lantern. PER-SCENE CHECK: same cat, same lantern, same glow, same meow - if one drifts, regenerate the scene, never edit the formula."
)


def validate(text):
    """The gate: UTF-8 text of 1 to 1000 characters, not only whitespace."""
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
