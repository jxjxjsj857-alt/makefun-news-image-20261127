#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news front page (1024x1024 PNG).

Renders a newspaper front page with a masthead, a lead story, six story
cards and a bottom ticker of further headlines. All text is drawn from the
strings below; nothing is fetched from the network.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 247, 240)
INK = (17, 17, 17)
RED = (178, 34, 34)
DARK = (24, 24, 28)
GREY = (90, 86, 78)
BLUE = (30, 64, 120)
TEAL = (14, 90, 84)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning lines that fit `width` pixels."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def card(draw, x, y, w, h, kicker, colour, headline, body):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10,
                           fill=(255, 255, 255),
                           outline=(200, 196, 186), width=2)
    draw.rectangle([x, y, x + w, y + 8], fill=colour)
    tx = x + 14
    draw.text((tx, y + 16), kicker, font=font(BOLD, 18), fill=colour)
    hl = wrap(draw, headline, font(BOLD, 24), w - 28)[:2]
    yy = draw_lines(draw, hl, tx, y + 42, font(BOLD, 24), INK, 27)
    bl = wrap(draw, body, font(REG, 18), w - 28)[:3]
    draw_lines(draw, bl, tx, yy + 2, font(REG, 18), (45, 45, 45), 21)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36

    # Masthead
    title = "THE WORLD IN ONE DAY"
    tf = font(BOLD, 58)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 26), title, font=tf, fill=INK)
    d.line([(mx, 104), (W - mx, 104)], fill=INK, width=4)
    d.line([(mx, 110), (W - mx, 110)], fill=INK, width=1)
    date = "Friday, 27 November 2026"
    df = font(BOLD, 26)
    dw = d.textlength(date, font=df)
    d.text(((W - dw) / 2, 120), date, font=df, fill=RED)
    sub = "One day's world news, summed up in one image"
    sf = font(REG, 21)
    sw = d.textlength(sub, font=sf)
    d.text(((W - sw) / 2, 152), sub, font=sf, fill=GREY)

    # Lead story
    ly, lh = 184, 152
    d.rounded_rectangle([mx, ly, W - mx, ly + lh], radius=10,
                        fill=(255, 255, 255),
                        outline=(200, 196, 186), width=2)
    d.rectangle([mx, ly, mx + 10, ly + lh], fill=RED)
    lx = mx + 28
    d.text((lx, ly + 14), "LEAD  \u00b7  NORTH KOREA",
           font=font(BOLD, 19), fill=RED)
    lead_head = "Kim Jong Un vows to expand nuclear arsenal"
    hl = wrap(d, lead_head, font(BOLD, 34), W - 2 * mx - 56)
    yy = draw_lines(d, hl, lx, ly + 40, font(BOLD, 34), INK, 40)
    lead_body = ("Pyongyang will build up its arsenal, including tactical "
                 "nuclear weapons, ignoring Donald Trump's diplomatic "
                 "overture.")
    bl = wrap(d, lead_body, font(REG, 21), W - 2 * mx - 56)
    draw_lines(d, bl, lx, yy + 2, font(REG, 21), (45, 45, 45), 26)

    # Six story cards, 2 columns x 3 rows
    gap = 14
    cw = (W - 2 * mx - gap) // 2
    ch = 172
    top = 350
    cards = [
        ("TRADE WAR", RED,
         "Trump tariff blitz hits India, China, EU",
         "US proposes a 25% tariff on Indian goods and hikes levies on "
         "China, the EU and Brazil. Vietnam races to beat 35% tariffs."),
        ("USA  \u00b7  THANKSGIVING STORM", BLUE,
         "Storm batters East Coast on Thanksgiving",
         "Gusts up to 70 mph cut power to 500,000+, cancel hundreds of "
         "flights and postpone the Macy's parade for the first time in a "
         "century."),
        ("EGYPT", RED,
         "Cairo fuel-tanker crash kills at least 31",
         "A tanker crash and fire on a Cairo highway leaves at least 31 "
         "dead. The driver has been detained."),
        ("THAILAND", TEAL,
         "Bangkok refinery fire forces evacuation",
         "A blaze at an oil refinery and depot injures several. Bangchak "
         "shuts all units; nearby residents are told to leave."),
        ("EUROPE  \u00b7  UKRAINE", BLUE,
         "EU split over \u20ac1.6tn budget and Kyiv aid",
         "Leaders divide over the 2028\u20132034 budget and a \u20ac45\u201349bn "
         "Ukraine loan. Zelenskyy warns of a new mass Russian strike on "
         "the grid."),
        ("SPACE  \u00b7  TECH", TEAL,
         "Musk: two SpaceX shares for every US child",
         "Every US child will receive two SpaceX shares, worth about "
         "$18bn in all. SpaceX may launch up to a million data-centre "
         "satellites."),
    ]
    for i, (kick, col, head, body) in enumerate(cards):
        x = mx + (i % 2) * (cw + gap)
        y = top + (i // 2) * (ch + gap)
        card(d, x, y, cw, ch, kick, col, head, body)

    # Bottom ticker
    ty = top + 3 * ch + 2 * gap + 8
    th = 116
    d.rounded_rectangle([mx, ty, W - mx, ty + th], radius=10, fill=DARK)
    d.text((mx + 18, ty + 8), "ALSO TODAY",
           font=font(BOLD, 18), fill=(255, 200, 60))
    tick = ("Gaza: Israeli strike kills Hamas security official and family  "
            "\u2022  Iran: explosions on three tankers in the Strait of "
            "Hormuz  \u2022  Houthis target Saudi Red Sea ports  \u2022  "
            "Pakistani astronaut first foreigner on a Chinese space mission  "
            "\u2022  DRC Ebola passes 12,000 cases  \u2022  Black Friday "
            "discounts deeper than last year  \u2022  Italy 2-1 South Korea, "
            "Davis Cup semis  \u2022  Gukesh\u2013Sindarov draw, chess Worlds  "
            "\u2022  Steelers release Aaron Rodgers")
    tl = wrap(d, tick, font(REG, 17), W - 2 * mx - 36)
    draw_lines(d, tl[:4], mx + 18, ty + 32, font(REG, 17),
               (235, 235, 235), 19)

    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
