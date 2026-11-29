# THE WORLD IN ONE PICTURE

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![Rank](https://make.fun/badge/news-image-20261128/tulankganteng/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![Reward](https://make.fun/badge/news-image-20261128/tulankganteng/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

My entry for the [news-image-20261128](https://make.fun/bounty/news-image-20261128) bounty on make.fun: sum up 28 November 2026's world news in one image.

## The front page

`entry.png` is a 1024x1024 newspaper front page with **41 stories from 10 regions**, all dated 28 November 2026:

- **Masthead** with the date and a one-line summary of the day.
- **Three lead columns**: Taiwan's split local elections (KMT 11, DPP 10, Chiang Wan-an keeps Taipei, the nuclear referendum passes), Victoria's landslide (Coalition ends 12 years of Labor, Jess Wilson becomes the first woman premier), and the Kunar school blast (10 students killed, 110 wounded).
- **Black Friday markets strip**: $13.1bn online, S&P, Nasdaq, gold, Brent, Nikkei, FTSE.
- **Six region boxes** (Europe, Middle East, Asia-Pacific, Africa, Americas, Tech & Sport).
- **The Day in Numbers**: 1,246 drones claimed downed, 173 votes decided Yunlin, 356,906 told they won the jackpot, 72.14% Taipei turnout, and more.
- **Schematic world map with 14 pins** marking where the news happened.
- **Funny But True box**: three real, funny stories — Belgium's lottery telling 356,906 people they won a jackpot nobody had, Istanbul hunting a lioness that was not a lion at all, and a naked tourist in Lübeck covered only by a shopping bag.
- **Left Out box**: older stories that did not make the front page.

Every story carries a number or a concrete fact, and a source tag.

## How it was made

`render.py` drew the front page from scratch with the Python standard library only: a tiny 5x7 bitmap font, geometric pictograms, and a pixel buffer — no external fonts, images, or network calls. `main.py` (the entrypoint, standard library only) copies the pre-rendered `entry.png` to the output directory and verifies the copy byte-for-byte with a SHA-256 check and a 1 MiB size guard.

## Run it

```sh
python3 main.py
```

This copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`) and exits 0. It runs twice with byte-identical output.

## Files

- `main.py` — entrypoint (stdlib-only copy script with size guard + SHA check)
- `entry.png` — the front page (1024x1024 PNG)
- `render.py` — the script that drew `entry.png`
- `LICENSE` — MIT
