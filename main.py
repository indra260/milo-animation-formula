#!/usr/bin/env python3
"""Write the Milo scene-locked animation formula to /output/entry.txt.

Deterministic, standard library only. The entry text is fixed: a
character/sound/look lock, prompt template, tool chain with settings,
and the five scenes of Milo the Orange Cat and the Rain Lantern.
"""

import os

ENTRY = """MILO LOCK:paste verbatim
CAT:'Milo, round orange tabby, cream muzzle/belly/paws, 3 forehead stripes, nicked left ear, amber eyes, teal collar+brass bell, 2.5-head body, soft 2D storybook ink'
NEG:extra cat/limbs, stripe/collar/bell drift, photo/3D/text
REF:turnaround(front/side/back) seed2608, ref@.85 all shots; last frame>next first
PROMPT:CAT+[action/place]+'rainy #1B2A4A night, wet cobbles, #FFB347 rim, gouache, 35mm push-in'+NEG
CHAIN:image>img2vid 16:9 1080p 24fps 5s/shot seed2608 CFG7 motion4/10 ref.85 denoise.35, 2x upscale, grade teal/amber grain8%
SOUND:rain -18dB unbroken; lantern hum 220Hz -24dB from S3; piano 72BPM E-G-A-G; bell on head-turns; no dialogue
SCENES:1 WS rainy street, shakes under awning 2 MS tracks pawprints to alley 3 CU dark paper lantern, bell rings, hum starts 4 nudges it, flame catches, amber on wet fur 5 WS glow fills street, rain eases, curls by lantern, pull-back
QC:stripes/collar/bell=ref, palette, audio levels; fail>regen same seed, never edit CAT
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
