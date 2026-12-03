# The World in One Day — 3 December 2026

A one-page newspaper front that sums up the world news of Thursday
3 December 2026: an oil tanker blast in the Strait of Hormuz, Russian
strikes across Ukraine, the Epstein Files Transparency Act passing the
US Congress, Nepal declaring 3,915 flood missing dead, Nvidia's chief
facing the Senate over China chips, and a migrant boat sinking off
Mauritania.

`draw.py` draws `entry.png` (1024x1024, under 1 MiB) from shapes and
text with Pillow — no photo, no network — and `main.ts` (Node 22)
copies it to the output directory. Re-running either step reproduces
the same bytes.

Run the renderer:

    python3 draw.py

Run the entry:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
