# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/alexback1/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/alexback1/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A broadsheet front page that sums up Saturday 28 November 2026 in one image: 40 dated stories across 8 regions, 13 drawn scenes, a numbers strip, a UTC wire strip, a map with numbered pins, source labels with HOW-SURE tags, and a date check that leaves earlier days' news out.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` copies the `entry.png` beside it to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`). It uses no network and reads no secrets.

## How the image is built

`compose.py` draws the whole page with Pillow: flat vector-style scenes drawn in code, no photographs, no network. The output is deterministic — two runs write byte-identical PNG files (1024×1024, under 1 MiB).
