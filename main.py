#!/usr/bin/env python3
"""One Formula, Same Face: reusable AI image recipe (deterministic)."""
import os

TEXT = """ONE FORMULA, SAME FACE: locks verbatim, swap [SLOTS].
FACE Mara Venn 34: long oval cheekbones>jaw; eyes 1-width apart, L hazel-amber R brown; low straight brows, R nicked; narrow bridge, upturned tip; thin upper/full lower lip, L dimple; porous freckled nose, 4mm scar under L eye; widow's-peak hairline.
STYLE+LIGHT, verbatim: 'matte gouache, dry-brush grain, indigo/ochre/bone/rust, soft key upper-left 45°, cool rim right, low-contrast, 3200K warm skin, cool ground.'
PROMPT: [FACE]+[STYLE+LIGHT]+[POSE=3/4 chin level]+[WARDROBE=rust coat]+[CAMERA=85mm eye-level]+[SCENE=rainy tram stop].
Same Mara (scar/dimple/2-tone eyes): 1 tram stop, glance left; 2 bakery, flour sleeve, laughing; 3 rooftop dusk, loose scarf, eyes shut. New face: rewrite FACE once.
PASS/FAIL: eye shape/spacing same? hands 5 fingers unmelted? scar/dimple, no drift? key upper-left? no new hue? grain even, no plastic noise? Fail: regenerate, never edit locks.
Change her world; never renegotiate her face."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)
    except Exception:
        pass
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except Exception:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
