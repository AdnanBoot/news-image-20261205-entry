#!/usr/bin/env python3
"""Broadsheet PNG renderer for World News — Saturday, 5 December 2026."""

import os
from pathlib import Path
from typing import NamedTuple
from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
PAD_X = 28
INNER_W = SIZE - PAD_X * 2
FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")

COLORS = {
    "bg": "#F7F2E7",
    "ink": "#14264C",
    "text": "#1C2B47",
    "lead": "#7A1F2B",
    "accent": "#0E6B6B",
    "card": "#FBF8F1",
    "border": "#C8BFA8",
    "banner": "#EFE9DA",
}


class Article(NamedTuple):
    kicker: str
    title: str
    copy: str
    lead: bool = False


TICKER_ITEMS = (
    "Bitcoin below $50,000, first time since Aug 2024",
    "Crypto fear index at a record low 4/100",
    "Kyiv struck a fourth straight day",
    "Five killed in fire at Russia's Sarov nuclear centre",
)

ARTICLES = (
    Article(
        kicker="UKRAINE • KYIV",
        title="Kyiv hit for a fourth straight day as ballistic missiles rain down",
        copy=(
            "Russian forces attacked Kyiv again on Friday evening with ballistic missiles, "
            "the fourth straight day of strikes on the capital. Two people were killed and "
            "ten injured in Friday's attacks, which followed a day of mourning declared by "
            "Mayor Vitali Klitschko. The UN human rights mission called the three days of "
            "daytime strikes some of the most intense on Kyiv since 2022; at least 20 people "
            "have been killed in the capital in that span, and the German embassy and "
            "National Opera House were damaged."
        ),
        lead=True,
    ),
    Article(
        kicker="MARKETS • CRYPTO",
        title="Bitcoin sinks below $50,000 as encryption fears trigger a rout",
        copy=(
            "Bitcoin fell below $50,000 on Friday for the first time since August 2024, "
            "trading as low as about $48,700 in its worst week since November 2022 — down "
            "roughly 15–18% on the week. The sell-off accelerated after the US National "
            "Security Agency warned on Wednesday that AI-company discoveries could affect "
            "encryption in use today. Officials say there is no immediate threat and no "
            "attack has been shown; the Crypto Fear and Greed Index hit a record low of "
            "4 out of 100."
        ),
    ),
    Article(
        kicker="LEBANON • BEIRUT",
        title="Grenade wounds three soldiers as Hezbollah's 'day of rage' grips Beirut",
        copy=(
            "A grenade and gunfire wounded three Lebanese soldiers patrolling near a "
            "Hezbollah protest by Beirut's airport road on Friday, the army said. It was "
            "the fourth consecutive day of protests after the government referred an "
            "explosives-smuggling case against 13 people to court on 1 December. Thirteen "
            "people were arrested and five soldiers wounded in the week's unrest; one "
            "soldier died on Tuesday after being hit by a car."
        ),
    ),
    Article(
        kicker="RUSSIA • SAROV",
        title="Fire at Russia's Sarov nuclear research centre kills five",
        copy=(
            "A fire at Russia's largest nuclear research centre in Sarov killed five "
            "workers. Officials said there was no radiation risk. Moscow said the blast "
            "happened during explosives testing."
        ),
    ),
    Article(
        kicker="BUSINESS • MUMBAI",
        title="India's central bank lifts its repo rate to 6% to tame inflation",
        copy=(
            "The Reserve Bank of India raised its policy repo rate by 50 basis points to "
            "6% in a move to tame inflation."
        ),
    ),
    Article(
        kicker="POLITICS • WASHINGTON",
        title="Ex-Trump adviser John Bolton jailed for six months over classified files",
        copy=(
            "Former Trump adviser John Bolton was sentenced to six months in prison for "
            "keeping classified documents. Separately, President Trump defended Nvidia "
            "chief Jensen Huang a day after the chip boss was grilled by senators, and "
            "Vice President Vance met Qatari and Emirati officials to coordinate outreach "
            "to Iran."
        ),
    ),
)

BRIEFS = (
    ("CHINA • BEIJING", "North Korea's Kim Jong Un concludes his state visit to China and heads home. (KCNA)"),
    ("HORN OF AFRICA", "The UN appeals for $2.8 billion in aid to tackle hunger and famine risk."),
    ("CHESS • WORLD CHAMPIONSHIP", "Game 9 ends in a draw; Sindarov holds a two-point lead over Gukesh."),
)


def load_ttf(name: str, pts: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONT_DIR / name), size=pts)


def draw_centered(d: ImageDraw.ImageDraw, y: float, msg: str, fnt: ImageFont.FreeTypeFont, hex_col: str) -> None:
    w = d.textlength(msg, font=fnt)
    d.text(((SIZE - w) / 2.0, y), msg, font=fnt, fill=hex_col)


def flow_lines(d: ImageDraw.ImageDraw, body: str, fnt: ImageFont.FreeTypeFont, limit_w: int) -> list[str]:
    out: list[str] = []
    cur = ""
    for word in body.split():
        nxt = word if not cur else f"{cur} {word}"
        if d.textlength(nxt, font=fnt) <= limit_w:
            cur = nxt
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def paint_header(d: ImageDraw.ImageDraw) -> int:
    f_h1 = load_ttf("DejaVuSerif-Bold.ttf", 44)
    f_tag = load_ttf("DejaVuSans-Bold.ttf", 12)
    f_day = load_ttf("DejaVuSans-Bold.ttf", 14)

    d.text((PAD_X, 36), "GLOBAL EDITION", font=f_tag, fill=COLORS["ink"])
    draw_centered(d, 18, "WORLD NEWS", f_h1, COLORS["ink"])
    r_tag = "VERIFIED BRIEF"
    d.text((SIZE - PAD_X - d.textlength(r_tag, font=f_tag), 36), r_tag, font=f_tag, fill=COLORS["ink"])

    d.line([(PAD_X, 72), (SIZE - PAD_X, 72)], fill=COLORS["ink"], width=2)
    d.line([(PAD_X, 76), (SIZE - PAD_X, 76)], fill=COLORS["border"], width=1)
    draw_centered(d, 80, "Saturday, 5 December 2026", f_day, COLORS["ink"])
    d.line([(PAD_X, 102), (SIZE - PAD_X, 102)], fill=COLORS["border"], width=1)

    band_y = 106
    band_h = 40
    d.rectangle([PAD_X, band_y, SIZE - PAD_X, band_y + band_h], fill=COLORS["banner"])
    f_tick = load_ttf("DejaVuSans-Bold.ttf", 11)
    draw_centered(d, band_y + 5, "  •  ".join(TICKER_ITEMS[:2]), f_tick, COLORS["ink"])
    draw_centered(d, band_y + 22, "  •  ".join(TICKER_ITEMS[2:]), f_tick, COLORS["ink"])
    d.line([(PAD_X, band_y + band_h + 2), (SIZE - PAD_X, band_y + band_h + 2)], fill=COLORS["ink"], width=2)
    return band_y + band_h + 10


def paint_card(d: ImageDraw.ImageDraw, art: Article, x0: int, y0: int, w: int, h: int) -> None:
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=COLORS["card"], outline=COLORS["border"], width=1)
    bar_col = COLORS["lead"] if art.lead else COLORS["accent"]
    d.rectangle([x0, y0, x0 + w, y0 + 6], fill=bar_col)

    tx = x0 + 14
    tw = w - 28
    ty = y0 + 14

    f_kick = load_ttf("DejaVuSans-Bold.ttf", 12)
    f_badge = load_ttf("DejaVuSans-Bold.ttf", 11)
    f_head = load_ttf("DejaVuSerif-Bold.ttf", 17)

    if art.lead:
        badge = "LEAD STORY"
        bw = int(d.textlength(badge, font=f_badge)) + 14
        d.rectangle([tx, ty, tx + bw, ty + 19], fill=COLORS["lead"])
        d.text((tx + 7, ty + 3), badge, font=f_badge, fill=COLORS["card"])
        d.text((tx + bw + 10, ty + 2), art.kicker, font=f_kick, fill=COLORS["lead"])
    else:
        d.text((tx, ty + 2), art.kicker, font=f_kick, fill=COLORS["accent"])

    ty += 26
    for hline in flow_lines(d, art.title, f_head, tw):
        d.text((tx, ty), hline, font=f_head, fill=COLORS["ink"])
        ty += 21

    ty += 6
    rem_h = (y0 + h - 8) - ty
    f_body = load_ttf("DejaVuSans.ttf", 15)
    lh = 20
    lines = flow_lines(d, art.copy, f_body, tw)
    if len(lines) * lh > rem_h:
        for sz, step in ((14, 18), (13, 17)):
            f_try = load_ttf("DejaVuSans.ttf", sz)
            l_try = flow_lines(d, art.copy, f_try, tw)
            f_body, lh, lines = f_try, step, l_try
            if len(l_try) * step <= rem_h:
                break

    for line in lines:
        if ty + lh <= y0 + h - 6:
            d.text((tx, ty), line, font=f_body, fill=COLORS["text"])
            ty += lh


def paint_footer(d: ImageDraw.ImageDraw, y_start: int) -> None:
    d.line([(PAD_X, y_start), (SIZE - PAD_X, y_start)], fill=COLORS["ink"], width=2)
    f_k = load_ttf("DejaVuSans-Bold.ttf", 12)
    f_b = load_ttf("DejaVuSans.ttf", 12)
    cy = y_start + 10
    for tag, detail in BRIEFS:
        lead_txt = f"{tag} — "
        lead_w = d.textlength(lead_txt, font=f_k)
        d.text((PAD_X, cy), lead_txt, font=f_k, fill=COLORS["accent"])
        d.text((PAD_X + lead_w, cy), detail, font=f_b, fill=COLORS["text"])
        cy += 23


def build_image(dest: str | Path = "entry.png") -> None:
    img = Image.new("RGB", (SIZE, SIZE), COLORS["bg"])
    drw = ImageDraw.Draw(img)

    top_y = paint_header(drw)
    foot_y = 934
    gap_x = 16
    gap_y = 12
    card_w = (INNER_W - gap_x) // 2
    net_h = foot_y - top_y - 10 - 2 * gap_y
    heights = (net_h // 3 + 26, net_h // 3, net_h - 2 * (net_h // 3) - 26)
    ys = (top_y, top_y + heights[0] + gap_y, top_y + heights[0] + heights[1] + 2 * gap_y)

    for i, art in enumerate(ARTICLES):
        c = i % 2
        r = i // 2
        paint_card(drw, art, PAD_X + c * (card_w + gap_x), ys[r], card_w, heights[r])

    paint_footer(drw, foot_y)
    img.save(dest, format="PNG", optimize=True)


if __name__ == "__main__":
    build_image(os.environ.get("DRAW_OUT", "entry.png"))
