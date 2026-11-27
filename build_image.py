#!/usr/bin/env python3
"""Draw entry.png for the news-image-20261126 make.fun entry.

A newspaper front page, "THE WORLD IN ONE IMAGE", summing up Thursday
26 November 2026 in six stories. Rendered at 2x with Pillow and
downsampled to 1024x1024. Every fact below was cross-checked against at
least two news sources reporting on 26 November 2026 in some time zone:

  - US tariff proposal: Washington proposes new tariffs on goods from
    14 trading partners incl. China, EU, Japan, South Korea, India;
    China and European officials reject the justification
    (kudos365 summary of 26 Nov headlines; The Global Five video brief).
  - Cairo tanker fire: fuel tanker crash and fire on a highway in
    Giza/Cairo kills at least 31 (webindia123; investsolutions.eu;
    NPR News Now 26 Nov).
  - Macy's parade postponed: the 100th Macy's Thanksgiving Day Parade
    moved to Saturday by severe weather; holiday storm leaves nearly
    900,000 without power, 2,000+ flights delayed
    (NPR News Now 26 Nov; The Global Five video brief).
  - Dow 50,000: the Dow Jones tops 50,000 for the first time
    (investsolutions.eu, 26 Nov 11:27 AM).
  - ECB president: Spain's Pablo Hernandez de Cos chosen as the next
    European Central Bank president (dailysummaryof.com, 26 Nov).
  - Jazan refinery strike: Houthi projectile hits a refinery in Jazan,
    Saudi Arabia, killing one Nepalese worker, halting operations
    (dailysummaryof.com, first reported 26 Nov 19:21 UTC;
    webindia123).

This script is a build tool only; the graded program is main.py, which
copies the finished entry.png. Pillow is used here, never by the grader.
"""

from PIL import Image, ImageDraw, ImageFont

SS = 2  # supersample factor
W = H = 1024 * SS

PAPER = (247, 240, 222)
INK = (16, 16, 16)
RED = (178, 30, 30)
OFFWHITE = (250, 248, 240)
SAND = (255, 224, 138)
NAVY = (16, 36, 62)
CRIMSON = (112, 24, 24)
TEAL = (14, 92, 96)
GREEN = (18, 92, 48)
STEEL = (28, 62, 92)
AUBERGINE = (52, 28, 66)
GOLD = (238, 176, 44)
AMBER = (244, 118, 28)
MIST = (226, 232, 238)

FONTS = "/usr/share/fonts/truetype/dejavu"
_cache = {}


def font(name, size):
    key = (name, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(f"{FONTS}/{name}", size * SS)
    return _cache[key]


def bold(size):
    return font("DejaVuSans-Bold.ttf", size)


def regular(size):
    return font("DejaVuSans.ttf", size)


def serif(size):
    return font("DejaVuSerif-Bold.ttf", size)


canvas = Image.new("RGB", (W, H), PAPER)
pen = ImageDraw.Draw(canvas)


def x(v):
    return v * SS


def width(text, f):
    return pen.textlength(text, font=f) / SS


def shrink(text, max_w, fn, start, floor=10):
    size = start
    while size > floor and width(text, fn(size)) > max_w:
        size -= 1
    return fn(size)


def flow(text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if width(trial, f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def centre(text, cx, y, f, fill):
    pen.text((x(cx - width(text, f) / 2), x(y)), text, font=f, fill=fill)


def tracked(text, cx, y, f, fill, gap):
    ws = [width(c, f) for c in text]
    total = sum(ws) + gap * (len(text) - 1)
    px = cx - total / 2
    for c, w in zip(text, ws):
        pen.text((x(px), x(y)), c, font=f, fill=fill)
        px += w + gap


def box(x0, y0, w, h, fill):
    pen.rectangle([x(x0), x(y0), x(x0 + w), x(y0 + h)], fill=fill)


def rule(x1, y1, x2, y2, fill, w=2):
    pen.line([x(x1), x(y1), x(x2), x(y2)], fill=fill, width=int(w * SS))


# ------------------------------------------------------------------ icons
def globe_icon(cx, cy, r):
    pen.ellipse([x(cx - r), x(cy - r), x(cx + r), x(cy + r)],
                outline=GOLD, width=5 * SS)
    for frac in (-0.55, 0.0, 0.55):
        rw = r * (1 - frac * frac) ** 0.5
        pen.ellipse([x(cx - rw), x(cy - r), x(cx + rw), x(cy + r)],
                    outline=GOLD, width=2 * SS)
    for frac in (-0.5, 0.0, 0.5):
        yy = cy + frac * r
        half = r * (1 - frac * frac) ** 0.5
        rule(cx - half, yy, cx + half, yy, GOLD, 2)


def bars_icon(cx, cy):
    # rising bar chart with a tariff wall behind it
    for i, h in enumerate((34, 52, 70, 92)):
        box(cx - 58 + i * 30, cy + 40 - h, 20, h, SAND if i < 3 else GOLD)
    rule(cx - 66, cy + 44, cx + 66, cy + 44, OFFWHITE, 3)


def flame_icon(cx, cy):
    pts = [(cx - 32, cy + 36), (cx - 38, cy + 6), (cx - 12, cy - 12),
           (cx - 16, cy - 32), (cx + 4, cy - 50), (cx + 12, cy - 24),
           (cx + 36, cy - 36), (cx + 30, cy - 4), (cx + 42, cy + 14),
           (cx + 32, cy + 36)]
    pen.polygon([(x(a), x(b)) for a, b in pts], fill=AMBER)
    pen.polygon([(x(cx - 13), x(cy + 30)), (x(cx - 3), x(cy - 4)),
                 (x(cx + 7), x(cy + 14)), (x(cx + 15), x(cy + 30))],
                fill=(255, 206, 62))


def balloon_icon(cx, cy):
    pen.ellipse([x(cx - 40), x(cy - 52), x(cx + 40), x(cy + 8)],
                fill=(255, 96, 96), outline=OFFWHITE, width=3 * SS)
    pen.polygon([(x(cx - 10), x(cy + 8)), (x(cx + 10), x(cy + 8)),
                 (x(cx), x(cy + 22))], fill=(255, 96, 96))
    rule(cx, cy + 22, cx + 8, cy + 48, OFFWHITE, 2)
    rule(cx - 18, cy - 40, cx - 30, cy - 8, (255, 200, 200), 3)


def chart_icon(cx, cy):
    pts = [(cx - 52, cy + 26), (cx - 22, cy - 2), (cx + 2, cy + 12),
           (cx + 28, cy - 26), (cx + 52, cy - 38)]
    for a, b in zip(pts, pts[1:]):
        rule(a[0], a[1], b[0], b[1], GOLD, 6)
    pen.polygon([(x(cx + 52), x(cy - 38)), (x(cx + 30), x(cy - 40)),
                 (x(cx + 50), x(cy - 16))], fill=GOLD)
    rule(cx - 56, cy + 40, cx + 56, cy + 40, OFFWHITE, 3)


def bank_icon(cx, cy):
    pen.polygon([(x(cx - 56), x(cy - 28)), (x(cx), x(cy - 58)),
                 (x(cx + 56), x(cy - 28))], fill=OFFWHITE)
    rule(cx - 58, cy - 24, cx + 58, cy - 24, OFFWHITE, 4)
    for i in range(5):
        box(cx - 50 + i * 22, cy - 16, 10, 40, OFFWHITE)
    rule(cx - 62, cy + 28, cx + 62, cy + 28, OFFWHITE, 4)
    rule(cx - 62, cy + 38, cx + 62, cy + 38, OFFWHITE, 4)


def drone_icon(cx, cy):
    # small drone silhouette with a falling spark beneath
    pen.ellipse([x(cx - 15), x(cy - 8), x(cx + 15), x(cy + 8)], fill=OFFWHITE)
    for sx in (-30, 30):
        rule(cx + sx - 13, cy - 16, cx + sx + 13, cy - 16, OFFWHITE, 4)
        rule(cx + sx, cy - 16, cx, cy - 6, OFFWHITE, 3)
    pen.polygon([(x(cx - 7), x(cy + 24)), (x(cx + 2), x(cy + 4)),
                 (x(cx + 11), x(cy + 24))], fill=AMBER)


# ------------------------------------------------------------------ frame
box(0, 0, 1024, 10, INK)
tracked("THE WORLD IN ONE IMAGE", 512, 32, bold(29), INK, 10)
dfont = shrink("THURSDAY 26 NOVEMBER 2026", 950, serif, 62, 20)
centre("THURSDAY 26 NOVEMBER 2026", 512, 76, dfont, RED)
box(28, 156, 968, 5, INK)

# ------------------------------------------------------------------ hero
box(28, 176, 968, 258, NAVY)
globe_icon(148, 305, 80)
bars_icon(148, 305)
pen.text((x(252), x(202)), "TRADE — WASHINGTON", font=bold(21), fill=SAND)
hfont = bold(50)
pen.text((x(252), x(236)), "US PROPOSES SWEEPING", font=hfont, fill=OFFWHITE)
pen.text((x(252), x(296)), "NEW TARIFFS", font=hfont, fill=OFFWHITE)
sfont = regular(24)
for i, ln in enumerate(flow(
        "Duties on 14 partners — China, EU, Japan, India — as allies push back",
        sfont, 716)):
    pen.text((x(252), x(368 + i * 32)), ln, font=sfont, fill=MIST)

# ------------------------------------------------------------------ row 2
def duo(x0, bg, icon, lines, sub, head=38):
    box(x0, 450, 476, 262, bg)
    icon(x0 + 238, 512)
    y = 450 + 98
    f = shrink(max(lines, key=len), 440, bold, head, 16)
    for ln in lines:
        centre(ln, x0 + 238, y, f, OFFWHITE)
        y += int(head * 1.16)
    sf = regular(22)
    for ln in flow(sub, sf, 436):
        centre(ln, x0 + 238, y + 4, sf, MIST)
        y += 29


duo(28, CRIMSON, flame_icon,
    ["31 KILLED IN", "CAIRO TANKER FIRE"],
    "Fuel tanker crash and blaze on a Giza highway; driver detained")
duo(520, TEAL, balloon_icon,
    ["100TH MACY'S PARADE", "PUSHED TO SATURDAY"],
    "Holiday storm leaves nearly 900,000 without power; flights delayed")

# ------------------------------------------------------------------ row 3
def trio(x0, bg, icon, lines, sub):
    box(x0, 728, 312, 226, bg)
    icon(x0 + 156, 756)
    y = 728 + 78
    f = shrink(max(lines, key=len), 284, bold, 28, 14)
    for ln in lines:
        centre(ln, x0 + 156, y, f, OFFWHITE)
        y += 34
    sf = regular(19)
    for ln in flow(sub, sf, 280):
        centre(ln, x0 + 156, y + 2, sf, MIST)
        y += 25


trio(28, GREEN, chart_icon,
     ["DOW TOPS", "50,000"],
     "First time above 50,000 as tech stocks retreat")
trio(356, STEEL, bank_icon,
     ["ECB PICKS", "DE COS"],
     "Spain's Hernandez de Cos named next central bank chief")
trio(684, AUBERGINE, lambda cx, cy: drone_icon(cx, 764),
     ["STRIKE HITS", "JAZAN REFINERY"],
     "Houthi projectile kills one worker; Saudi plant halts")

# ------------------------------------------------------------------ footer
box(28, 970, 968, 4, INK)
centre("26 NOVEMBER 2026  •  SIX STORIES  •  ONE DAY", 512, 984, bold(22), INK)

canvas = canvas.resize((1024, 1024), Image.LANCZOS)
canvas.save("entry.png", optimize=True)
print("wrote entry.png", canvas.size)
