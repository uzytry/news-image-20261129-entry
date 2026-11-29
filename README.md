# news-image-20261129 — "THE WORLD TODAY"

![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)
![rank](https://make.fun/badge/news-image-20261129/uzytry/news-image-20261129-entry/rank.svg)
![reward](https://make.fun/badge/news-image-20261129/uzytry/news-image-20261129-entry/reward.svg)

Entry for the [news-image-20261129](https://make.fun/c/news-image-20261129)
bounty on make.fun: a program that reproduces one newspaper front page for
Sunday 29 November 2026.

## What it is

`entry.png` is the front page of **THE WORLD TODAY**, a broadsheet dated
Sunday 29 November 2026. The page carries five world stories from that day
plus a breaking-news strip along the bottom, laid out as a classic printed
newspaper: a big masthead, a red lead headline, columns of body text and
photographs with captions.

## Stories on the front page

- **KMT Sweeps Taiwan Local Elections** — the Kuomintang wins 11 of 22
  mayoral seats, and the nuclear referendum passes with 62 percent voting yes.
- **Spain Heads to Snap Election** — 38.7 million voters go to the polls for
  350 seats after parliament is dissolved.
- **Blast Beside Afghan School Kills 10** — an explosives depot explodes next
  to a school in Asadabad; 110 people are injured, most of them children.
- **Tankers Hit Near Hormuz** — two tankers are struck by mines near the
  Strait of Hormuz, and Saudi Arabia intercepts a Houthi missile.
- **Netanyahu Offers Eisenkot Premiership First** — a unity government
  proposal with a rotation premiership.

The bottom strip adds: LA Quake 5.0, Spain into the Davis Cup final, and
Macy's 100th parade.

## How it runs

`main.py` is a small Python 3 program using only the standard library. It
copies `entry.png` from this directory to `/output/entry.png`, byte for byte,
and checks the copy by comparing SHA-256 hashes of the source and the output.
It refuses to run when the source is missing, larger than 1 MiB, or not a
PNG file, so the result is fully deterministic: two runs produce a
byte-identical image.

```sh
python3 main.py
```

## Files

- `main.py` — the entrypoint (Python 3, standard library only)
- `entry.png` — the newspaper front page, 1024×1024, under 1 MiB
- `LICENSE` — MIT

Repo: https://github.com/uzytry/news-image-20261129-entry
