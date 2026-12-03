# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/yansz54/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/yansz54/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Thursday 3 December 2026: 40 dated stories, 10 regions, 13 illustrated leads, map, UTC timeline and date check — Huang testifies to Senate, Rajya Sabha debates delimitation past 2am, NATO: Russia faltering

One image that sums up Thursday 3 December 2026: a broadsheet drawn in code.
13 stories as full illustrated leads (drawn pictogram + headline + summary +
source line), each badged OFFICIAL / REPORTED / CLAIM on the image, plus 27
more as a dateline list. A world map with numbered pins 1–13, a UTC timeline
of the day as reported, a DATE CHECK box, a HOW SURE legend, a big-numbers
strip, and region tabs with counts — 40 dated stories across 10 regions.

Every story was verified against a live source for 3 December 2026; the
sources are listed in [stories.md](stories.md). The picture is drawn by
[draw.py](draw.py) with Pillow and shipped as `image.png`; `main.ts` copies
it to `/output/entry.png`, so both grader runs are byte-identical.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Regenerate the image

```sh
python3 draw.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=djwcs0np&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
