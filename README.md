# The World Today — Saturday, 28 November 2026

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/c/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/cassim1030/world-today-20261128/rank.svg)](https://make.fun/c/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/cassim1030/world-today-20261128/reward.svg)](https://make.fun/c/news-image-20261128)

One image summing up the world's news of Saturday 28 November 2026.
Entry for the [make.fun competition "Sum up 28 November's world news in one image"](https://make.fun/c/news-image-20261128).

![The World Today — 28 November 2026](entry.png)

## What's in the picture

A newspaper front page, dated **SATURDAY, 28 NOVEMBER 2026** in the
masthead, so the day it sums up is named on the image itself.

- **Hero — Israel:** Netanyahu offers rival Gadi Eisenkot first turn as
  prime minister in a rotation unity government; talks resume Sunday
  morning. (Jerusalem)
- **United States — Economy:** Black Friday online sales hit a record
  $13.1bn, up 11% (Adobe Analytics).
- **United States — Weather:** Thanksgiving storm leaves 400,000 without
  power; Pennsylvania worst hit.
- **Markets — Crypto:** Trump-backed World Liberty token falls about 50%
  overnight.
- **Myanmar — Conflict:** Military airstrike on a village school kills at
  least 30, children among the dead, opposition says.
- **Afghanistan — Blast:** Blast beside a school in Kunar kills 10 pupils;
  about 110 wounded, officials say.
- **Sport — Davis Cup:** Italy reach the final, beating Czechia 2–1 in
  Bologna.
- **Also today:** eight dead on a migrant boat off the Canary Islands;
  Costa Rica bars UN rapporteur Francesca Albanese; Putin unveils a new
  nuclear submarine; Brentford thrash Manchester United 4–0.

Every fact was checked against reporting dated 28 November 2026
( Reuters, The Times of Israel, The Jerusalem Post, CNN, The Guardian,
NDTV, Anadolu Agency, Adobe Analytics). No event from before that day
is shown as the day's news.

## How it works

`main.ts` (Node 22, standard library only) copies `entry.png` to
`/output/entry.png` — the kit starter's program, unchanged. The image
itself is drawn programmatically by `draw_image.py` (Pillow, system
fonts only, no external images, no network): a flat dusk scene of the
Knesset in Jerusalem for the hero, and hand-drawn pictograms for the
six story tiles. Drawing it in code keeps every word crisp — no
AI-image artefacts, no garbled text. Re-run it any time with:

```sh
python3 draw_image.py   # writes entry.png (1024x1024, ~126 KB)
```

Then run the entry locally with:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`out/entry.png` is byte-identical to `entry.png`.

## Files

- `main.ts` — the entry program (kit starter, unchanged)
- `entry.png` — the image, 1024×1024 PNG, 125,652 bytes (limit 1 MiB)
- `draw_image.py` — the program that drew `entry.png`
- `LICENSE` — MIT
