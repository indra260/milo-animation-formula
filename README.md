# Milo Lock: Paste Verbatim — Scene-Locked Animation Formula

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/indra260/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/indra260/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for the [make.fun bounty](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d):
a formula a studio could hand to a model so AI animation of Milo the
Orange Cat and the Rain Lantern holds character, sound and look from
the first rainy street to the lantern's glow.

The formula (998 characters, inside the 1–1000 gate) locks Milo three
ways at once — a verbatim character block with exact markings, collar
and proportions, negative locks against drift, and a turnaround
reference fed at fixed strength to every shot with last-frame
chaining — then fixes the chain numerically (seed, CFG, motion,
denoise, fps, shot length), the sound (rain-bed and lantern-hum
levels, piano tempo and motif, no dialogue), and the look (hex
palette, gouache, 35mm push-in, one teal/amber grade), applied across
five numbered scenes ending in a per-shot QC regenerate rule. Chosen
by a three-way duel against the judge's rubric; see `DUEL.md`.

## Contents

- `main.py` — deterministic, dependency-free writer of the formula
- `DUEL.md` — three concept directions, rubric scores, verdict
- `LICENSE` — MIT

## Run

```sh
python3 main.py
```

Writes the formula as UTF-8 to `/output/entry.txt` (creating the
directory if needed). Repeated runs are byte-identical.
