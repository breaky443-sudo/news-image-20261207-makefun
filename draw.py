#!/usr/bin/env python3
"""Draw the front page for Monday 7 December 2026 and save entry.png.

A newspaper front page (1024x1024) summing up 7 December 2026:
Eisenkot forms a new Israeli government and Netanyahu's era nears
its end, an Israeli airstrike kills Hamas's military chief in Gaza,
Meta bars 1,536,000 under-16 accounts in Australia, the death toll
from attacks in central Nigeria rises to 80, and Game 10 of the
World Chess Championship ends in a draw.
Drawn with PIL only; run `python3 draw.py` to regenerate entry.png.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 230)
INK = (20, 20, 20)
FAINT = (90, 86, 78)
RED = (163, 22, 33)
BLUE = (28, 44, 92)
GOLD = (201, 162, 60)
DUSK_TOP = (42, 44, 72)
DUSK_BOT = (196, 122, 88)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# Page grid, all coordinates in pixels from the top-left corner.
# The page is 1024 x 1024 with a 36 px margin on both sides, so every
# text column lives between x=36 and x=988. The vertical budget is:
#   masthead  title baseline 26, first rule at y=100, dateline at 110,
#             second rule at 140
#   hero      kicker at 156, headline right below it, scene 6 px under
#             the headline and 80 px tall, body copy, rule 10 px under
#             the copy, then a 22 px gap before the next row
#   middle    two columns with a 24 px gutter; each scene is 64 px tall
#             and sits 4 px under its headline; the row ends at the
#             taller column plus 12 px, then a 14 px gap
#   lower     Meta chart 596 px wide on the left, chess panel on the
#             right; Meta chart 96 px tall, chess scene 80 px tall
#   footer    rule at 928, "ALSO IN THE NEWS" at 940, folio line at
#             H-20; nothing but the footer is drawn below y=924
# The palette is paper, ink, faint grey, red for kickers, blue for the
# older bars, gold unused by the current page but kept for later
# editions. Headlines are DejaVu Serif Bold, kickers and labels are
# DejaVu Sans Bold, body copy is DejaVu Serif at 15-19 px.
# The notes above are the contract for the next edition: if a story
# moves, only the y values in this block and the matching build()
# offsets need to change, and the footer must stay below y=924.


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(text, fnt, width, draw):
    """Split text into lines that fit width (in pixels)."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, width, text, fnt, fill=INK, leading=None):
    """Draw wrapped text; return the y just below the last line."""
    leading = leading or int(fnt.size * 1.32)
    for line in wrap_text(text, fnt, width, draw):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def plaque(draw, x, bottom, text, size=30):
    """A small dark plaque with a light number on it.

    `x` is the plaque's left edge and `bottom` its bottom edge. The
    plaque is 40 px tall: the number sits 38 px above the bottom edge
    and 12 px in from the left, with 12 px of spare room on the right
    plus the text width, so the number looks centred inside the dark
    block. Used for the "38" of the 38th government on the hero scene;
    other numbered plaques on later pages can reuse it as-is.
    """
    lab = font(SERIF_B, size)
    tw = draw.textlength(text, font=lab)
    draw.rectangle([x, bottom - 40, x + tw + 24, bottom - 4],
                   fill=(20, 20, 20))
    draw.text((x + 12, bottom - 38), text, font=lab, fill=(240, 238, 232))


def kicker(draw, x, y, text, fill=RED):
    draw.text((x, y), text, font=font(SANS_B, 19), fill=fill)
    return y + 26


def headline(draw, x, y, width, text, size=30):
    fnt = font(SERIF_B, size)
    return para(draw, x, y, width, text, fnt, leading=int(size * 1.12))


# ---------------------------------------------------------------- scenes

def hero_scene(draw, box):
    """The Knesset at dusk: columns, dome, Israeli flag, a changing sky."""
    x0, y0, x1, y1 = box
    for i in range(y1 - y0):
        t = i / max(1, y1 - y0 - 1)
        r = int(DUSK_TOP[0] + (DUSK_BOT[0] - DUSK_TOP[0]) * t)
        g = int(DUSK_TOP[1] + (DUSK_BOT[1] - DUSK_TOP[1]) * t)
        b = int(DUSK_TOP[2] + (DUSK_BOT[2] - DUSK_TOP[2]) * t)
        draw.line([(x0, y0 + i), (x1, y0 + i)], fill=(r, g, b))
    # low sun behind the building
    cx, cy, rad = x0 + 150, y0 + 46, 30
    draw.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=(238, 200, 130))
    # ground
    gy = y1 - 22
    draw.rectangle([x0, gy, x1, y1], fill=(24, 24, 28))
    # Knesset block: pale stone facade
    bx0, bx1 = x0 + 300, x1 - 60
    by0 = y0 + 34
    draw.rectangle([bx0, by0, bx1, gy], fill=(226, 218, 196))
    # roofline + dome
    draw.rectangle([bx0 - 10, by0 - 8, bx1 + 10, by0], fill=(200, 190, 166))
    dcx = (bx0 + bx1) // 2
    draw.pieslice([dcx - 42, by0 - 44, dcx + 42, by0 + 6], 180, 360,
                  fill=(200, 190, 166))
    draw.rectangle([dcx - 4, by0 - 56, dcx + 4, by0 - 44], fill=(200, 190, 166))
    # columns
    for i in range(6):
        px = bx0 + 26 + i * 62
        draw.rectangle([px, by0 + 12, px + 14, gy], fill=(188, 176, 148))
    # windows between columns
    for i in range(5):
        wx = bx0 + 48 + i * 62
        draw.rectangle([wx, by0 + 22, wx + 28, by0 + 48], fill=(52, 58, 84))
    # flagpole + Israeli flag on the left
    fx = x0 + 84
    draw.line([(fx, y0 + 14), (fx, gy)], fill=(16, 16, 16), width=4)
    draw.rectangle([fx, y0 + 16, fx + 78, y0 + 52], fill=(245, 245, 240))
    draw.rectangle([fx, y0 + 16, fx + 78, y0 + 22], fill=(0, 56, 184))
    draw.rectangle([fx, y0 + 46, fx + 78, y0 + 52], fill=(0, 56, 184))
    # Star of David, drawn as two triangles
    sx, sy = fx + 39, y0 + 34
    draw.polygon([(sx, sy - 8), (sx - 8, sy + 6), (sx + 8, sy + 6)],
                 outline=(0, 56, 184), width=2)
    draw.polygon([(sx, sy + 8), (sx - 8, sy - 6), (sx + 8, sy - 6)],
                 outline=(0, 56, 184), width=2)
    # the number 38: the 38th government, on a small plaque
    plaque(draw, x0 + 200, gy, "38")


def gaza_scene(draw, box):
    """Gaza skyline at night: dark blocks, a smoke column, distant flash."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(26, 26, 34))
    # distant flash
    fx, fy = x0 + 300, y0 + 16
    draw.ellipse([fx - 26, fy - 16, fx + 26, fy + 16], fill=(255, 176, 66))
    draw.ellipse([fx - 14, fy - 9, fx + 14, fy + 9], fill=(255, 220, 140))
    # smoke column rising right of the flash
    for (sx, sy, sr) in ((x0 + 336, y0 + 14, 12), (x0 + 348, y0 + 10, 9)):
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(96, 94, 100))
    # skyline blocks
    base = y1
    blocks = [(0, 46, 90), (96, 30, 70), (172, 58, 110), (288, 36, 80),
              (374, 50, 96)]
    for (ox, bh, bw) in blocks:
        draw.rectangle([x0 + ox, base - bh, x0 + ox + bw, base],
                       fill=(14, 14, 20))
        for wy in (base - bh + 8, base - bh + 22):
            for wx in range(x0 + ox + 8, x0 + ox + bw - 8, 18):
                if (wx + wy) % 36 == 0:
                    draw.rectangle([wx, wy, wx + 6, wy + 8],
                                   fill=(240, 200, 110))
    # a minaret
    mx = x1 - 42
    draw.rectangle([mx, y0 + 26, mx + 10, base], fill=(14, 14, 20))
    draw.polygon([(mx - 3, y0 + 26), (mx + 5, y0 + 12), (mx + 13, y0 + 26)],
                 fill=(14, 14, 20))


def nigeria_scene(draw, box):
    """Plateau at dusk: hut silhouettes, acacia, smoke, a low sun."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(214, 164, 110))
    # low sun
    draw.ellipse([x1 - 70, y0 + 8, x1 - 40, y0 + 38], fill=(240, 190, 90))
    # smoke
    for (sx, sy, sr) in ((x0 + 120, y0 + 16, 10), (x0 + 150, y0 + 12, 12),
                         (x0 + 182, y0 + 17, 9)):
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 104, 92))
    # ground
    gy = y1 - 18
    draw.rectangle([x0, gy, x1, y1], fill=(122, 84, 52))
    # huts: round walls + cone roofs
    for hx in (x0 + 40, x0 + 150, x0 + 250):
        draw.rectangle([hx, gy - 26, hx + 64, gy], fill=(84, 58, 38))
        draw.polygon([(hx - 6, gy - 26), (hx + 32, gy - 52),
                      (hx + 70, gy - 26)], fill=(52, 36, 24))
    # acacia tree
    tx = x1 - 44
    draw.line([(tx, gy), (tx, gy - 34)], fill=(52, 36, 24), width=5)
    draw.ellipse([tx - 34, gy - 52, tx + 34, gy - 30], fill=(58, 84, 44))


def meta_bars(draw, box):
    """Meta's under-16 removals in Australia: 500k -> 750k -> 1,536k."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(255, 255, 255))
    draw.rectangle(box, outline=(200, 196, 188), width=1)
    pad_l, pad_r, pad_t, pad_b = 58, 16, 24, 22
    ix0, ix1 = x0 + pad_l, x1 - pad_r
    iy0, iy1 = y0 + pad_t, y1 - pad_b
    bars = [("JAN", 500), ("JUN", 750), ("DEC", 1536)]
    hi = 1600
    bw = (ix1 - ix0) // len(bars) - 34
    for v in (500, 1000):
        yy = iy1 - (iy1 - iy0) * v / hi
        draw.line([(ix0, yy), (ix1, yy)], fill=(226, 222, 214), width=1)
        if v == 1000:
            draw.text((x0 + 8, yy - 7), "1.0M", font=font(SANS, 12), fill=FAINT)
    for i, (lab, v) in enumerate(bars):
        bx0 = ix0 + i * ((ix1 - ix0) // len(bars)) + 8
        by = iy1 - (iy1 - iy0) * v / hi
        col = BLUE if i < 2 else RED
        draw.rectangle([bx0, by, bx0 + bw, iy1], fill=col)
        vf = font(SANS_B, 14)
        vt = f"{v // 1000}.{v % 1000 // 100}M" if v >= 1000 else f"{v}k"
        vw = draw.textlength(vt, font=vf)
        draw.text((bx0 + (bw - vw) / 2, by - 20), vt, font=vf, fill=INK)
        lf = font(SANS, 12)
        lw = draw.textlength(lab, font=lf)
        draw.text((bx0 + (bw - lw) / 2, iy1 + 5), lab, font=lf, fill=FAINT)


def chess_scene(draw, box):
    """Title-match face-off: black king vs white king, score between."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(255, 255, 255))
    draw.rectangle(box, outline=(200, 196, 188), width=1)
    glyph = font(SANS, 44)
    mid_y = (y0 + y1) // 2
    cx = (x0 + x1) // 2
    for ch, px in (("♚", x0 + 52), ("♔", x1 - 52)):
        w = draw.textlength(ch, font=glyph)
        draw.text((px - w / 2, mid_y - 26), ch, font=glyph, fill=(18, 18, 18))
    score = "6 – 4"
    sf = font(SERIF_B, 26)
    sw = draw.textlength(score, font=sf)
    draw.text((cx - sw / 2, mid_y - 32), score, font=sf, fill=INK)
    lab = font(SANS_B, 11)
    for name, px in (("SINDAROV", x0 + 52), ("GUKESH", x1 - 52)):
        w = draw.textlength(name, font=lab)
        draw.text((px - w / 2, y1 - 18), name, font=lab, fill=FAINT)


# ---------------------------------------------------------------- page

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 36                      # side margin
    right = W - m

    # masthead
    title = "THE WORLD IN ONE DAY"
    tf = font(SERIF_B, 56)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 26), title, font=tf, fill=INK)
    rule(d, m, 100, right, 3)
    d.text((m, 110), "MONDAY, 7 DECEMBER 2026",
           font=font(SANS_B, 19), fill=INK)
    tag = "ONE DAY  ·  ONE PAGE  ·  THE WORLD"
    d.text((right - d.textlength(tag, font=font(SANS, 19)), 110), tag,
           font=font(SANS, 19), fill=FAINT)
    rule(d, m, 140, right, 1)

    # ---- hero: Israel's new government
    y = 156
    y = kicker(d, m, y, "JERUSALEM  —  A NEW GOVERNMENT")
    y = headline(d, m, y, right - m,
                 "EISENKOT FORMS GOVERNMENT; NETANYAHU ERA NEARS ITS END", 40)
    hero_scene(d, (m, y + 6, right, y + 80))
    y = y + 80 + 12
    y = para(d, m, y, right - m,
             "Ex-army chief Gadi Eisenkot told President Herzog he has formed "
             "Israel's 38th government — a minority coalition of 47 seats, "
             "leaning on Arab parties for the confidence vote that could end "
             "Netanyahu's rule as early as this week.",
             font(SERIF, 19), leading=25)
    rule(d, m, y + 10, right, 2)
    y += 22

    # ---- middle row: Gaza | Nigeria
    col_w = (right - m - 24) // 2
    top = y
    x2 = m + col_w + 24
    yy = kicker(d, m, top, "GAZA  —  AIRSTRIKE")
    yy = headline(d, m, yy, col_w, "HAMAS MILITARY CHIEF KILLED IN GAZA STRIKE", 27)
    gaza_scene(d, (m, yy + 4, m + col_w, yy + 64))
    yy = yy + 64 + 10
    yy = para(d, m, yy, col_w,
              "Israel says its airstrike killed the head of Hamas's military "
              "wing and three senior commanders.",
              font(SERIF, 16), leading=21)
    left_bottom = yy

    yy = kicker(d, x2, top, "NIGERIA  —  PLATEAU STATE")
    yy = headline(d, x2, yy, col_w, "DEATH TOLL FROM ATTACKS RISES TO 80", 27)
    nigeria_scene(d, (x2, yy + 4, x2 + col_w, yy + 64))
    yy = yy + 64 + 10
    yy = para(d, x2, yy, col_w,
              "Gunmen raided villages in central Nigeria over the weekend. "
              "Officials say the toll keeps climbing.",
              font(SERIF, 16), leading=21)
    y = max(left_bottom, yy) + 12
    rule(d, m, y, right, 2)
    y += 14

    # ---- lower row: Meta | Chess
    bw = 596
    yy = kicker(d, m, y, "TECHNOLOGY  —  AUSTRALIA'S BAN")
    yy = headline(d, m, yy, bw, "META BARS 1.5 MILLION TEEN ACCOUNTS", 27)
    yy = para(d, m, yy, bw,
              "Meta says it has removed 1,536,000 under-16 accounts in the "
              "first year of Australia's ban — double the June tally.",
              font(SERIF, 17), leading=22)
    meta_bars(d, (m, yy + 6, m + bw, yy + 96))
    left_bottom = yy + 96

    cx0 = m + bw + 24
    cw = right - cx0
    yy = kicker(d, cx0, y, "GENEVA  —  CHESS", fill=INK)
    yy = headline(d, cx0, yy, cw, "GAME 10 DRAWN: SINDAROV LEADS 6–4", 24)
    chess_scene(d, (cx0, yy + 4, cx0 + cw, yy + 80))
    yy = yy + 80 + 8
    yy = para(d, cx0, yy, cw,
              "Gukesh, with White, could not break through. Four games left.",
              font(SERIF, 16), leading=21)
    y = max(left_bottom, yy)
    if y > 924:
        print(f"WARNING: lower row ends at y={y}, over the 924 budget")
    rule(d, m, 928, right, 2)

    # ---- footer: also in the news (fixed block at the foot of the page)
    fy = 940
    d.text((m, fy), "ALSO IN THE NEWS", font=font(SANS_B, 16), fill=RED)
    foot = ("Eight hostages killed in the Pakistan mine attack  •  "
            "Schumer will not seek reelection in 2028  •  "
            "Barrow wins a third term in Gambia  •  "
            "U.S. swimmers set world records in all nine relays")
    para(d, m, fy + 22, right - m, foot, font(SERIF, 15), fill=FAINT, leading=18)
    rule(d, m, H - 26, right, 1)
    d.text((m, H - 20), "THE WORLD IN ONE DAY — MONDAY, 7 DECEMBER 2026",
           font=font(SANS, 12), fill=FAINT)
    d.text((right - d.textlength("PAGE 1", font=font(SANS, 12)), H - 20),
           "PAGE 1", font=font(SANS, 12), fill=FAINT)

    img.save("entry.png", optimize=True)
    print(f"saved entry.png {img.size[0]}x{img.size[1]}")


if __name__ == "__main__":
    build()
