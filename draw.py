import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024
PAPER = (246, 241, 231)
NAVY = (22, 40, 63)
NAVY_DARK = (15, 29, 47)
GOLD = (201, 162, 39)
INK = (34, 34, 34)
MUTED = (90, 90, 90)
CARD = (255, 255, 255)
RULE = (180, 172, 156)
RED = (179, 38, 30)
BLUE = (32, 82, 122)
TEAL = (15, 118, 110)
PURPLE = (91, 44, 111)
ORANGE = (214, 106, 24)

FONT_DIRS = [
    "/usr/share/fonts/truetype/dejavu",
    "/usr/share/fonts/TTF",
    "/usr/local/share/fonts",
]


def load_font(names, size):
    for folder in FONT_DIRS:
        for name in names:
            path = os.path.join(folder, name)
            if os.path.isfile(path):
                return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def serif_bold(size):
    return load_font(["DejaVuSerif-Bold.ttf", "DejaVuSans-Bold.ttf"], size)


def sans_bold(size):
    return load_font(["DejaVuSans-Bold.ttf"], size)


def sans(size):
    return load_font(["DejaVuSans.ttf"], size)


def wrap(d, text, font, width):
    words = text.split(" ")
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if d.textlength(trial, font=font) <= width or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def text_block(d, x, y, text, font, color, width, leading):
    lines = wrap(d, text, font, width)
    for line in lines:
        d.text((x, y), line, font=font, fill=color)
        y += leading
    return y


def chip(d, x, y, s, bg):
    d.rounded_rectangle([x, y, x + s, y + s], radius=14, fill=bg, outline=RULE, width=2)


def icon_ship(d, x, y, s):
    d.polygon(
        [(x + s * 0.08, y + s * 0.62), (x + s * 0.92, y + s * 0.62),
         (x + s * 0.82, y + s * 0.86), (x + s * 0.18, y + s * 0.86)],
        fill=NAVY,
    )
    d.rectangle([x + s * 0.16, y + s * 0.30, x + s * 0.38, y + s * 0.60], fill=RED)
    d.rectangle([x + s * 0.40, y + s * 0.30, x + s * 0.62, y + s * 0.60], fill=BLUE)
    d.rectangle([x + s * 0.64, y + s * 0.30, x + s * 0.86, y + s * 0.60], fill=TEAL)
    d.rectangle([x + s * 0.16, y + s * 0.44, x + s * 0.86, y + s * 0.47], fill=(255, 255, 255))
    d.line([x + s * 0.50, y + s * 0.10, x + s * 0.50, y + s * 0.30], fill=NAVY, width=4)
    d.line([x + s * 0.10, y + s * 0.93, x + s * 0.90, y + s * 0.93], fill=BLUE, width=3)


def icon_blast(d, x, y, s):
    cx = x + s * 0.50
    cy = y + s * 0.38
    pts = []
    for i in range(24):
        ang = math.pi * 2 * i / 24
        r = s * 0.30 if i % 2 == 0 else s * 0.14
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(pts, fill=ORANGE)
    d.ellipse([cx - s * 0.10, cy - s * 0.10, cx + s * 0.10, cy + s * 0.10], fill=GOLD)
    d.rectangle([x + s * 0.08, y + s * 0.68, x + s * 0.30, y + s * 0.92], fill=NAVY)
    d.rectangle([x + s * 0.36, y + s * 0.60, x + s * 0.58, y + s * 0.92], fill=(70, 70, 70))
    d.rectangle([x + s * 0.64, y + s * 0.72, x + s * 0.92, y + s * 0.92], fill=NAVY)
    d.line([x + s * 0.08, y + s * 0.92, x + s * 0.92, y + s * 0.92], fill=INK, width=3)


def icon_flame(d, x, y, s):
    d.rectangle([x + s * 0.10, y + s * 0.78, x + s * 0.90, y + s * 0.92], fill=NAVY)
    d.rectangle([x + s * 0.18, y + s * 0.62, x + s * 0.34, y + s * 0.78], fill=(70, 70, 70))
    d.rectangle([x + s * 0.66, y + s * 0.66, x + s * 0.82, y + s * 0.78], fill=(70, 70, 70))
    cx = x + s * 0.50
    d.polygon(
        [(cx, y + s * 0.06), (cx + s * 0.20, y + s * 0.34), (cx + s * 0.24, y + s * 0.52),
         (cx + s * 0.12, y + s * 0.66), (cx - s * 0.12, y + s * 0.66),
         (cx - s * 0.24, y + s * 0.52), (cx - s * 0.20, y + s * 0.34)],
        fill=ORANGE,
    )
    d.polygon(
        [(cx, y + s * 0.30), (cx + s * 0.11, y + s * 0.48), (cx, y + s * 0.62),
         (cx - s * 0.11, y + s * 0.48)],
        fill=GOLD,
    )


def icon_tanker(d, x, y, s):
    d.polygon(
        [(x + s * 0.06, y + s * 0.60), (x + s * 0.94, y + s * 0.60),
         (x + s * 0.84, y + s * 0.84), (x + s * 0.16, y + s * 0.84)],
        fill=NAVY,
    )
    d.rectangle([x + s * 0.14, y + s * 0.44, x + s * 0.86, y + s * 0.60], fill=TEAL)
    d.polygon(
        [(x + s * 0.30, y + s * 0.44), (x + s * 0.42, y + s * 0.16),
         (x + s * 0.54, y + s * 0.44)],
        fill=INK,
    )
    d.ellipse([x + s * 0.62, y + s * 0.18, x + s * 0.76, y + s * 0.32], fill=ORANGE)
    d.ellipse([x + s * 0.66, y + s * 0.22, x + s * 0.72, y + s * 0.28], fill=GOLD)
    d.line([x + s * 0.08, y + s * 0.92, x + s * 0.92, y + s * 0.92], fill=BLUE, width=3)


def icon_missile(d, x, y, s):
    cx = x + s * 0.50
    d.polygon([(cx, y + s * 0.06), (cx + s * 0.11, y + s * 0.24), (cx - s * 0.11, y + s * 0.24)], fill=RED)
    d.rectangle([cx - s * 0.11, y + s * 0.24, cx + s * 0.11, y + s * 0.62], fill=NAVY)
    d.rectangle([cx - s * 0.11, y + s * 0.40, cx + s * 0.11, y + s * 0.44], fill=GOLD)
    d.polygon([(cx - s * 0.11, y + s * 0.62), (cx - s * 0.26, y + s * 0.76), (cx - s * 0.11, y + s * 0.70)], fill=RED)
    d.polygon([(cx + s * 0.11, y + s * 0.62), (cx + s * 0.26, y + s * 0.76), (cx + s * 0.11, y + s * 0.70)], fill=RED)
    d.polygon(
        [(cx, y + s * 0.78), (cx + s * 0.08, y + s * 0.88), (cx, y + s * 0.94), (cx - s * 0.08, y + s * 0.88)],
        fill=ORANGE,
    )
    d.ellipse([x + s * 0.10, y + s * 0.14, x + s * 0.18, y + s * 0.22], fill=GOLD)
    d.ellipse([x + s * 0.82, y + s * 0.30, x + s * 0.90, y + s * 0.38], fill=GOLD)
    d.ellipse([x + s * 0.10, y + s * 0.52, x + s * 0.16, y + s * 0.58], fill=GOLD)


LEAD = {
    "kicker": "TRADE  —  WASHINGTON",
    "headline": "US UNVEILS NEW TARIFFS ON 14 PARTNERS",
    "body": "The US Trade Representative proposes duties of up to 20% on goods from China, the EU, Japan, South Korea, Taiwan, India and eight others, blaming excess factory capacity.",
}

CELLS = [
    {
        "kicker": "UKRAINE WAR  —  KYIV",
        "color": BLUE,
        "headline": "MISSILES HIT KYIV AS UKRAINE STRIKES BACK",
        "body": "Russian ballistic missiles wound seven in Kyiv and hit grain ships near Odesa. Ukraine says it struck a Russian air base, damaging five planes.",
        "icon": "blast",
    },
    {
        "kicker": "MIDDLE EAST  —  GAZA",
        "color": RED,
        "headline": "NINE KILLED IN GAZA STRIKES",
        "body": "Israeli strikes kill nine in Gaza, including Hamas-appointed deputy education minister Khaled Abu Nada, a third straight night of attacks despite the ceasefire.",
        "icon": "flame",
    },
    {
        "kicker": "ENERGY  —  THE GULF",
        "color": TEAL,
        "headline": "GULF ON EDGE AS TANKERS AND REFINERY HIT",
        "body": "Houthis claim a strike on Saudi Arabia's Ras Tanura refinery. Iran says two ships struck mines in the Strait of Hormuz.",
        "icon": "tanker",
    },
    {
        "kicker": "ASIA  —  PYONGYANG",
        "color": PURPLE,
        "headline": "KIM ORDERS WIDER NUCLEAR DEPLOYMENT",
        "body": "Kim Jong Un calls for tactical nuclear weapons to be deployed more widely, raising fresh fears over proliferation and deterrence.",
        "icon": "missile",
    },
]

TICKER = [
    "Trump and Rutte warn Russia not to widen the war; US clears $522m F-16 aid for Kyiv",
    "Judges urge dropping the bribery charge in Netanyahu's trial",
    "UK net migration falls to 77,000, lowest since 1997",
    "Cairo fuel tanker fire kills 31",
    "Duran Duran guitarist Andy Taylor dies at 65",
    "EU leaders meet in Brussels on budget and Ukraine funding",
    "Solomon Islands signs a security treaty with Australia",
]

ICONS = {
    "ship": icon_ship,
    "blast": icon_blast,
    "flame": icon_flame,
    "tanker": icon_tanker,
    "missile": icon_missile,
}


def render(path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 112, W, 118], fill=GOLD)
    title_font = serif_bold(62)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=title_font)
    d.text(((W - tw) / 2, 26), title, font=title_font, fill=(255, 255, 255))
    date_font = sans_bold(24)
    date_text = "THURSDAY, 26 NOVEMBER 2026"
    dw = d.textlength(date_text, font=date_font)
    d.text((28, 124), date_text, font=date_font, fill=NAVY)
    tag_font = sans(18)
    tag_text = "WORLD NEWS IN ONE IMAGE"
    gw = d.textlength(tag_text, font=tag_font)
    d.text((W - 28 - gw, 127), tag_text, font=tag_font, fill=MUTED)
    d.line([28, 156, W - 28, 156], fill=RULE, width=2)
    chip(d, 28, 176, 150, (232, 226, 210))
    icon_ship(d, 36, 184, 134)
    kx = 200
    d.text((kx, 176), LEAD["kicker"], font=sans_bold(20), fill=RED)
    head_font = sans_bold(38)
    hy = 204
    for line in wrap(d, LEAD["headline"], head_font, W - kx - 28):
        d.text((kx, hy), line, font=head_font, fill=NAVY)
        hy += 46
    body_font = sans(21)
    text_block(d, kx, hy + 6, LEAD["body"], body_font, INK, W - kx - 28, 28)
    d.line([28, 384, W - 28, 384], fill=RULE, width=2)
    cell_w = 480
    cell_h = 226
    positions = [(28, 400), (516, 400), (28, 642), (516, 642)]
    for cell, (cx, cy) in zip(CELLS, positions):
        d.rounded_rectangle([cx, cy, cx + cell_w, cy + cell_h], radius=10, fill=CARD, outline=RULE, width=2)
        d.text((cx + 18, cy + 14), cell["kicker"], font=sans_bold(17), fill=cell["color"])
        hfont = sans_bold(25)
        hlines = wrap(d, cell["headline"], hfont, cell_w - 36)
        yy = cy + 40
        for line in hlines[:2]:
            d.text((cx + 18, yy), line, font=hfont, fill=NAVY)
            yy += 31
        bfont = sans(18)
        text_block(d, cx + 18, yy + 6, cell["body"], bfont, INK, 336, 24)
        chip(d, cx + cell_w - 106, cy + cell_h - 106, 88, (238, 234, 222))
        ICONS[cell["icon"]](d, cx + cell_w - 100, cy + cell_h - 100, 76)
    d.rectangle([0, 884, W, H], fill=NAVY_DARK)
    d.text((28, 898), "ALSO TODAY", font=sans_bold(20), fill=GOLD)
    tick_font = sans(17)
    tick_text = "   •   ".join(TICKER)
    text_block(d, 28, 926, tick_text, tick_font, (235, 235, 235), W - 56, 22)
    img.save(path, format="PNG", optimize=True)


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    render(target)
