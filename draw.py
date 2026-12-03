#!/usr/bin/env python3
"""Render entry.png: a one-page newspaper front that sums up the world news
of Thursday 3 December 2026.

Run from the repository root:

    python3 draw.py

Writes entry.png (1024x1024, under 1 MiB). Everything is drawn from shapes
and text with Pillow: no photo, no network, no external asset beyond the
DejaVu fonts shipped with the system. The output is deterministic: the same
bytes on every run.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 246, 238)
INK = (26, 26, 26)
MUTED = (90, 90, 90)
NAVY = (15, 42, 68)
GOLD = (201, 162, 39)
WHITE = (255, 255, 255)
LINE = (212, 205, 190)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def load(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns the lines that fit inside max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_one_line(draw, text, path, start, max_w, floor=12):
    """The largest font size at which the text fits on a single line."""
    size = start
    while size > floor:
        fnt = load(path, size)
        if draw.textlength(text, font=fnt) <= max_w:
            return fnt
        size -= 2
    return load(path, floor)


def fit_lines(draw, text, path, start, max_w, max_lines, floor=12):
    """The largest font size at which the text wraps to at most max_lines."""
    size = start
    while size > floor:
        fnt = load(path, size)
        if len(wrap(draw, text, fnt, max_w)) <= max_lines:
            return fnt, wrap(draw, text, fnt, max_w)
        size -= 2
    fnt = load(path, floor)
    return fnt, wrap(draw, text, fnt, max_w)


# --- Pictograms: small geometric drawings, one per story. ---

def pic_globe_burst(d, cx, cy, r, color):
    """A globe with a burst above it: the Hormuz tanker blast."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=5)
    d.ellipse([cx - r * 0.45, cy - r, cx + r * 0.45, cy + r],
              outline=color, width=3)
    d.line([cx - r, cy, cx + r, cy], fill=color, width=3)
    bx, by, br = cx + r * 0.55, cy - r * 0.75, r * 0.42
    for ang in range(0, 360, 45):
        import math
        a = math.radians(ang)
        x1 = bx + br * 0.7 * math.cos(a)
        y1 = by + br * 0.7 * math.sin(a)
        x2 = bx + br * 1.25 * math.cos(a)
        y2 = by + br * 1.25 * math.sin(a)
        d.line([x1, y1, x2, y2], fill=color, width=4)
    d.ellipse([bx - br * 0.45, by - br * 0.45, bx + br * 0.45,
               by + br * 0.45], fill=color)


def pic_blast(d, cx, cy, r, color):
    """An explosion burst: the strikes on Kyiv."""
    import math
    for k, (inner, outer) in enumerate(((0.35, 0.75), (0.5, 1.0))):
        pts = []
        for i in range(16):
            ang = math.radians(i * 22.5)
            rad = r * (outer if i % 2 == 0 else inner)
            pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
        d.polygon(pts, outline=color, width=4 if k == 0 else 3)
    d.ellipse([cx - r * 0.22, cy - r * 0.22, cx + r * 0.22, cy + r * 0.22],
              fill=color)


def pic_document(d, cx, cy, r, color):
    """A document with a seal: the Epstein files bill."""
    d.rectangle([cx - r * 0.62, cy - r * 0.85, cx + r * 0.62, cy + r * 0.85],
                outline=color, width=4)
    for i, y in enumerate((cy - r * 0.45, cy - r * 0.1, cy + r * 0.25)):
        w = r * 0.85 if i < 2 else r * 0.55
        d.line([cx - r * 0.42, y, cx - r * 0.42 + w, y], fill=color, width=4)
    d.ellipse([cx + r * 0.28, cy + r * 0.45, cx + r * 0.78, cy + r * 0.95],
              outline=color, width=4)
    d.ellipse([cx + r * 0.42, cy + r * 0.59, cx + r * 0.64, cy + r * 0.81],
              fill=color)


def pic_peaks(d, cx, cy, r, color):
    """Mountain peaks: the Nepal floods."""
    d.polygon([(cx - r, cy + r * 0.6), (cx - r * 0.35, cy - r * 0.75),
               (cx + r * 0.2, cy + r * 0.6)], outline=color, width=4)
    d.polygon([(cx - r * 0.15, cy + r * 0.6), (cx + r * 0.4, cy - r * 0.35),
               (cx + r, cy + r * 0.6)], outline=color, width=4)
    d.line([cx - r, cy + r * 0.6, cx + r, cy + r * 0.6], fill=color, width=3)
    d.line([(cx - r * 0.15, cy + r * 0.6), (cx, cy + r * 0.85),
            (cx + r * 0.15, cy + r * 0.6)], fill=color, width=3)


def pic_chip(d, cx, cy, r, color):
    """A processor chip: Nvidia in the Senate."""
    d.rectangle([cx - r * 0.6, cy - r * 0.6, cx + r * 0.6, cy + r * 0.6],
                outline=color, width=4)
    d.rectangle([cx - r * 0.28, cy - r * 0.28, cx + r * 0.28, cy + r * 0.28],
                outline=color, width=3)
    for i in (-1, 0, 1):
        off = i * r * 0.42
        d.line([cx + off, cy - r * 0.6, cx + off, cy - r * 0.92],
               fill=color, width=4)
        d.line([cx + off, cy + r * 0.6, cx + off, cy + r * 0.92],
               fill=color, width=4)
        d.line([cx - r * 0.6, cy + off, cx - r * 0.92, cy + off],
               fill=color, width=4)
        d.line([cx + r * 0.6, cy + off, cx + r * 0.92, cy + off],
               fill=color, width=4)


def pic_waves(d, cx, cy, r, color):
    """A boat on waves: the Mauritania sinking."""
    d.polygon([(cx - r, cy - r * 0.25), (cx + r, cy - r * 0.25),
               (cx + r * 0.6, cy + r * 0.3), (cx - r * 0.6, cy + r * 0.3)],
              outline=color, width=4)
    d.line([cx, cy - r * 0.25, cx, cy - r * 0.95], fill=color, width=4)
    d.polygon([(cx, cy - r * 0.95), (cx, cy - r * 0.35),
               (cx + r * 0.65, cy - r * 0.35)], outline=color, width=3)
    for dy in (r * 0.55, r * 0.8):
        d.arc([cx - r, cy + dy - r * 0.22, cx - r * 0.08,
               cy + dy + r * 0.22], 0, 180, fill=color, width=3)
        d.arc([cx + r * 0.08, cy + dy - r * 0.22, cx + r,
               cy + dy + r * 0.22], 0, 180, fill=color, width=3)


def card(d, x, y, w, h, accent, pic, headline, sub):
    """One story card: accent strip, pictogram, headline, subtext.

    The text sizes step down until the whole block fits inside the card,
    so nothing ever spills past the card's bottom edge.
    """
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=LINE, width=2)
    d.rectangle([x, y, x + w, y + 8], fill=accent)
    pic(d, x + w // 2, y + 62, 32, accent)
    top = y + 112
    bottom = y + h - 12
    for hsize, ssize in [(26, 20), (25, 19), (24, 19), (24, 18), (22, 18),
                         (22, 17), (20, 16)]:
        hfnt, hlines = fit_lines(d, headline, SANS_BOLD, hsize, w - 36, 2)
        sfnt, slines = fit_lines(d, sub, SANS, ssize, w - 36, 3)
        block = (len(hlines) * (hfnt.size + 6) - 6 + 8
                 + len(slines) * (sfnt.size + 5) - 5)
        if top + block <= bottom:
            break
    ty = top
    for line in hlines:
        d.text((x + w // 2, ty), line, font=hfnt, fill=INK, anchor="ma")
        ty += hfnt.size + 6
    ty += 8
    for line in slines:
        d.text((x + w // 2, ty), line, font=sfnt, fill=MUTED, anchor="ma")
        ty += sfnt.size + 5


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead.
    d.rectangle([0, 0, W, 150], fill=NAVY)
    title_f = fit_one_line(d, "THE WORLD IN ONE DAY", SERIF_BOLD, 64, W - 80)
    d.text((W // 2, 56), "THE WORLD IN ONE DAY", font=title_f, fill=WHITE,
           anchor="mm")
    date_f = load(SANS_BOLD, 29)
    d.text((W // 2, 116), "THURSDAY  ·  3 DECEMBER 2026", font=date_f,
           fill=GOLD, anchor="mm")

    # Lead story: tanker blast in the Strait of Hormuz.
    lx, ly, lw, lh = 40, 170, 944, 250
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=WHITE, outline=LINE,
                width=2)
    d.rectangle([lx, ly, lx + lw, ly + 8], fill=(14, 124, 107))
    pic_globe_burst(d, lx + lw - 110, ly + lh // 2 + 4, 78, (14, 124, 107))
    lead_f = fit_one_line(d, "TANKER BLAST IN STRAIT OF HORMUZ",
                          SERIF_BOLD, 46, 660)
    d.text((lx + 28, ly + 52), "TANKER BLAST IN STRAIT OF HORMUZ",
           font=lead_f, fill=INK, anchor="lm")
    sub_f = load(SANS, 22)
    for i, line in enumerate(wrap(
            d, "An oil tanker explodes after hitting a sea mine as it "
            "leaves the strait, the IRGC says, under US air cover.",
            sub_f, 660)):
        d.text((lx + 28, ly + 118 + i * 32), line, font=sub_f, fill=MUTED,
               anchor="lm")
    tag_f = load(SANS_BOLD, 17)
    d.text((lx + 28, ly + 208), "HORMUZ  ·  IRAN WAR", font=tag_f,
           fill=(14, 124, 107), anchor="lm")

    # Row one: three cards.
    card(d, 40, 440, 304, 240, (176, 58, 46), pic_blast,
         "RUSSIAN STRIKES KILL 25 IN UKRAINE",
         "A shopping centre in Kyiv is hit; Germany summons Russia's "
         "envoy over embassy damage.")
    card(d, 360, 440, 304, 240, (43, 94, 167), pic_document,
         "EPSTEIN FILES BILL PASSES CONGRESS",
         "The Senate votes unanimously; the transparency act now goes "
         "to President Trump.")
    card(d, 680, 440, 304, 240, (59, 74, 90), pic_peaks,
         "NEPAL DECLARES 3,915 MISSING DEAD",
         "The missing from August's floods are declared dead; the "
         "toll nearly doubles.")

    # Row two: two wide cards.
    card(d, 40, 700, 464, 240, (46, 125, 50), pic_chip,
         "NVIDIA CHIEF FACES SENATE ON CHINA CHIPS",
         "Jensen Huang testifies in public as lawmakers press him over "
         "chips reaching China.")
    card(d, 520, 700, 464, 240, (183, 121, 31), pic_waves,
         "MIGRANT BOAT SINKS OFF MAURITANIA",
         "More than 100 people are feared dead in the latest Atlantic "
         "crossing disaster.")

    # Footer.
    foot_f = load(SANS, 18)
    d.text((W // 2, 968),
           "Six stories that defined the day — drawn from reports of "
           "3 December 2026",
           font=foot_f, fill=MUTED, anchor="mm")

    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
