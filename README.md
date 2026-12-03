# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/MiokoTech/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/MiokoTech/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A one-page newspaper front that sums up the world news of Thursday 3 December 2026: an oil tanker blast in the Strait of Hormuz, Russian strikes across Ukraine, the Epstein Files Transparency Act passing the US Congress, Nepal declaring 3,915 flood missing dead, Nvidia's chief facing the Senate over China chips, and a migrant boat sinking off Mauritania.

`draw.py` draws `entry.png` (1024x1024, under 1 MiB) from shapes and text with Pillow — no photo, no network — and `main.ts` (Node 22) copies it to the output directory. Re-running either step reproduces the same bytes.

## Stories in the image

1. **Lead** — an oil tanker is hit by a sea mine and explodes in the Strait of Hormuz.
2. Russian strikes kill 25 in Ukraine, including a shopping centre in Kyiv.
3. The Epstein Files Transparency Act passes the US Congress.
4. Nepal declares 3,915 people missing in the August floods dead.
5. Nvidia chief Jensen Huang faces the Senate over China chips.
6. A migrant boat sinks off Mauritania; more than 100 are feared dead.

## Verification

Re-running `python3 draw.py` or `node main.ts` reproduces the same `entry.png` bytes every time (sha256 `d2de6542daa631135dd5090bf265687dc0d4463547955eb76db376406f71bff3`).

## Run it

```sh
python3 draw.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=7v6ngb2n&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
