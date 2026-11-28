# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/vansouthrace/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/vansouthrace/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

One image summing up the world's news of **Saturday, 28 November 2026**.

## The image

A clean news poster, drawn entirely in code with Python/PIL (`render.py`,
no photos, no AI-generated imagery). A navy header names the day in large
type — "SATURDAY, 28 NOVEMBER 2026" — above six panels, one per story,
each with a simple drawn illustration, a short headline and a one-line
summary:

1. **Afghanistan** — Blast beside a school in Kunar kills 7 pupils; a depot
   explosion wounds about 100.
2. **Ukraine** — Russia claims a record 1,246 Ukrainian drones shot down
   overnight; Kyiv offers a Black Sea ceasefire.
3. **Taiwan** — Local elections and a nuclear referendum held as China sends
   33 warplanes and 8 warships around the island.
4. **Australia** — Labor loses Victoria after 12 years; Jess Wilson to
   become the state's first elected woman premier.
5. **Kenya** — Doomsday cult leader Paul Mackenzie convicted of the
   manslaughter of 123 followers in the Shakahola case.
6. **Saudi Arabia** — A Houthi cruise missile is shot down over Riyadh,
   the third weapon fired at the kingdom in 72 hours.

A footer strip adds two more of the day's items: Spain votes Sunday in a
snap election, and Germany passes a record €556bn budget. Every story was
checked against the day's reporting (AP / Reuters wire round-ups) and is
stated as reported, without hype or speculation.

## How it runs

`main.ts` (Node 22, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR` (default `/output`). A plain copy is byte-identical
on every run.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Competition

https://make.fun/c/news-image-20261128
