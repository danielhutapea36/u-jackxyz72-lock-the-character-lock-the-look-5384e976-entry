"""Write Milo's rocket video formula to /output/entry.txt.

Deterministic, stdlib only: no network, no randomness, no clock.
The formula locks one original character across six shots and one voice.
"""

import os

FORMULA = (
    "MILO'S ROCKET \u2014 60s, 6 shots x 10s. Milo, 9, kid inventor: round face, "
    "freckles, messy copper hair, forehead goggles, teal overalls "
    "#0E7C7B, cream shirt, brass tool belt #C08A2C, 4 heads tall. "
    "1 LOCK: ref sheet (front, side, 3/4; happy, focused, worried) + paste "
    "this anchor in every prompt: face, hair, outfit, palette, "
    "proportions. 2 SHOT: [Milo + anchor] + action + camera + light + style "
    "'flat 3D, soft daylight, teal/cream/brass only' + NEG 'no extra limbs, "
    "no outfit change, no colour drift'. 3 KEEP: seed 42, same ref + "
    "LoRA/adapter, one wardrobe, same rocket and garage; cut on "
    "action, match last frame to next first; reject goggle drift. 4 VOICE: one young voice, "
    "pitch/speed fixed, max 12 words per line, one session; "
    "lip-sync phoneme pass, check m/b frames. 5 FINISH: upscale 1080p, "
    "interpolate 24fps, deflicker, re-anchor drift; export "
    "H.264 16:9. FIX: face off? re-paste anchor, raise ref weight. Voice "
    "wobbles? re-record, never mix takes. Flicker? re-render, "
    "seed locked."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
