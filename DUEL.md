# Duel — Scene-Locked: The Milo Animation Formula

Gate: `/output/entry.txt` UTF-8, 1–1000 characters. Judge order:
(1) on-story prompt formula scene-by-scene, (2) character lock,
(3) sound lock (rain + lantern hum), (4) concrete workflow/tool
chain/settings, (5) visual quality/coherent look. "A formula a
stranger could run without asking a question" beats a clever sketch.

## Three directions

### A. Reference-sheet only
Generate a Milo turnaround sheet, feed it as image reference to every
shot, keep one seed. Strong identity, but says nothing about sound,
grade, camera, or what to do when a shot drifts; a stranger still
guesses settings and audio.

### B. Verbatim prompt-block only
One frozen character description pasted into every prompt plus a
negative prompt. Cheap and followable, but text alone drifts:
stripes, collar and proportions mutate between scenes, and there is
no continuity mechanism between shots.

### C. Hybrid lock (winner)
Frozen verbatim CAT block + negative locks + turnaround reference at
fixed strength + last-frame-to-first-frame chaining + one numeric
settings row + fixed audio stems (rain bed level, hum frequency/level,
piano tempo/motif) + hex palette/grade + five numbered scenes from
rainy street to lantern glow + per-shot QC with a regenerate rule
(same prompt/seed, never edit the CAT block).

## Scores vs rubric (0–5 each)

| Direction | On-story scenes | Cat lock | Sound lock | Concrete chain | Look | Total |
|---|---|---|---|---|---|---|
| A ref-only | 3 | 4 | 0 | 2 | 2 | 11 |
| B text-only | 4 | 3 | 3 | 3 | 3 | 16 |
| C hybrid | 5 | 5 | 5 | 5 | 4 | 24 |

Fatal weaknesses first: A fails criterion 3 outright (no sound);
B fails criterion 2 in practice (text drift, no ref, no chaining).
C's only cost is density — at 1000 characters it must be telegraphic,
so every line carries numbers (seed, CFG, dB, BPM, hex) instead of
adjectives. Trimming rule: cut connective prose before cutting a
parameter, a lock, or a scene beat.
