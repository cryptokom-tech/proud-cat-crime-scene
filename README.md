# Proud Cat, Obvious Crime Scene

[![make.fun](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8.svg)](https://make.fun/c/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8)
[![rank](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/cryptokom-tech/proud-cat-crime-scene/rank.svg)](https://make.fun/c/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8)
[![reward](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/cryptokom-tech/proud-cat-crime-scene/reward.svg)](https://make.fun/c/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8)

Entry for the make.fun bounty **"Proud Cat, Obvious Crime Scene: Wordless
Picture Contest"**
(`u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8`).

`main.py` copies the finished illustration (`entry.png`, bundled in this
repo) to `/output/entry.png` — 1024×1024 PNG, 1,029,196 bytes, under the
1 MiB gate. No Pillow, no font, no network needed at run time: the image
is pre-rendered, so the grader machine renders exactly what was judged
locally.

The gag, wordless: a smug orange tabby sits upright, chest puffed, eyes
half-closed in serene self-satisfaction, right beside the terracotta
flowerpot it knocked over — dark soil spilled in a trail across the
wooden floor, the green plant flopped on its side. Proud cat, obvious
mess, total innocence. The joke reads at a glance.

Four candidates were generated and judged locally against the judge's
brief (on-subject, joke at a glance, clean staging, cat expression,
craft and charm). The orange tabby won: the deadpan smug expression and
the unmistakable soil trail beat a grey cat with spilled coffee (close
second), a cream-cat close-up (wide innocent eyes, less smug), and a
tuxedo cat on a windowsill (cat and mess too far apart, busier room).

## Run

```sh
python3 main.py   # writes /output/entry.png (falls back to ./output/)
```

Runs in well under a second. Python 3.13 in the grader; tested locally
on Python 3.12 with the same flags.

## License

MIT — see [LICENSE](LICENSE).
