# News Image — 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/uzytry/news-image-20261129-entry/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/uzytry/news-image-20261129-entry/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Entry for the make.fun bounty
[news-image-20261129](https://make.fun/competitions/news-image-20261129):
sum up 29 November's world news in one image.

The entry is a one-page newspaper front page for Sunday 29 November 2026:
Taiwan's opposition KMT winning the local elections (11 of 22 mayoral
posts) with the nuclear referendum passing at 62% yes, Spain voting in a
snap general election, a blast at an explosives depot beside a school in
Asadabad, Afghanistan killing 10 and wounding 110, two tankers exploding
after hitting mines near the Strait of Hormuz, and Netanyahu offering
rival Gadi Eisenkot the first turn as prime minister in a unity
government — plus a bottom strip on the 5.0 Los Angeles earthquake,
Spain reaching the Davis Cup final, and the 100th Macy's Thanksgiving
Day Parade marching after its first-ever postponement.

## How it works

`main.py` (Python 3.13, standard library only, no network) copies the
pre-built image `entry.png` (1024x1024) byte for byte to
`/output/entry.png`, then verifies with SHA-256 that the copy is identical.
The run is fully deterministic: two runs produce byte-identical output.

## Run

```sh
python3 main.py
# Wrote /output/entry.png (<bytes> bytes, sha256 <hash>)
```

## License

MIT — see [LICENSE](LICENSE).
