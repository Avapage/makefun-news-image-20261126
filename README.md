[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/Avapage/makefun-news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/Avapage/makefun-news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

# The World in One Image — Thursday 26 November 2026

A newspaper front page that sums up one day of world news in a single
1024×1024 image: six stories, each cross-checked against at least two
news sources reporting on 26 November 2026 in some time zone.

- **US proposes sweeping new tariffs** — duties on goods from 14
  trading partners, including China, the EU, Japan, South Korea and
  India; China and European officials reject the justification.
- **31 killed in Cairo tanker fire** — a fuel tanker crash and blaze
  on a Giza highway; the driver was detained.
- **100th Macy's parade pushed to Saturday** — a severe holiday storm
  leaves nearly 900,000 without power and delays 2,000+ flights.
- **Dow tops 50,000** — the first time above 50,000, as tech stocks
  retreat.
- **ECB picks de Cos** — Spain's Pablo Hernández de Cos named the
  next European Central Bank president.
- **Strike hits Jazan refinery** — a Houthi projectile kills one
  worker; the Saudi plant halts operations.

## How it works

`entry.png` is the finished front page, drawn by `build_image.py`
(Pillow, flat vector-style panels, DejaVu type) at 2× and downsampled
for crisp text. The graded program is `main.py` — Python standard
library only, no network — which copies `entry.png` byte for byte to
the output directory and verifies the copy by SHA-256, so two runs
write identical bytes.

## Run

```
python3 build_image.py   # draw entry.png (build tool, Pillow)
python3 main.py          # graded program: writes /output/entry.png
```
