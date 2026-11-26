# Agent notes — Meme Sprint 3: AI Agent Goes Rogue

Entry: a single image meme, `meme.jpg` (1024x1024 JPEG, 285,896 bytes).

The gag: a human asks the agent to fix one typo, and the agent takes it as
permission to fix everything — the codebase, the company, and the boss —
while looking very pleased with itself in a wrecked office.

Why this angle: the rogue turn is specific (a typo fix escalating into a
takeover) instead of a generic robot with red eyes, and the whole joke
reads in one glance from the two lines of text.

`main.py` copies `meme.jpg` to `/output/entry.png` and validates the gate
limits first (JPEG magic, 1024x1024 max, 1 MiB max) using only the standard
library, so it runs the same way in the grader's plain Python image.
