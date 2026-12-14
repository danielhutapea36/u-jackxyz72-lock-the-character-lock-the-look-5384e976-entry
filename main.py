#!/usr/bin/env python3
"""Lock the Character, Lock the Look entry.

Writes one reusable AI video formula (original character Milo) to
/output/entry.txt. Deterministic: stdlib only, no network, no randomness,
no clock; the same bytes on every run.
"""

import os

FORMULA = (
    "LOCKED LOOK \u2014 Milo Builds a Rocket, 60s, 6x10s. "
    "1 Milo, 9: round face, 3 freckles/cheek, copper buzz cut, teal overalls, "
    "striped shirt, red sneakers, brass goggles. "
    "Palette teal #0E7C7B, cream, brass #C08A2C. Head 1/4 height. "
    "Outfit, hair, palette never change. "
    "2 REF SHEET: front, 3/4, side, 5 faces, 3 poses, white; "
    "first frame of every shot. "
    "3 SHOT: '[Milo+anchors], [action], [medium, eye level], [warm key left], "
    "[soft 3D], NEG: extra limbs, new face, new clothes, text'. "
    "4 KEEP: seed 42; same ref every shot; LoRA/adapter 0.7 if supported; "
    "same wrench, rocket, garage, pegboard; cut on action, match eyeline. "
    "5 SOUND: one boy voice, bright, 140wpm, pitch +2; one session, all lines; "
    "max 8 words/shot; lip-sync from audio, mouth shut on pauses; hum -24dB; "
    "ukulele loop; SFX on the beat. "
    "6 FINISH: upscale 2x, 24fps, deflicker, re-pin ref if drift; "
    "1080x1920 H.264 12Mbps. "
    "7 FIX: face drifts: up ref weight, same seed. "
    "Voice shifts: re-record, no mixed takes. "
    "Flicker: lock seed, less denoise."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
