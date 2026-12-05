#!/usr/bin/env python3
"""Deterministic broadsheet renderer for news-image-20261205."""

from __future__ import annotations

from dataclasses import dataclass
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


CANVAS_SIZE = 1024
MARGIN_X = 28
CONTENT_WIDTH = CANVAS_SIZE - 2 * MARGIN_X

# Verified broadsheet palette
PALETTE = {
    "ivory": "#F7F2E7",
    "navy": "#14264C",
    "body": "#1C2B47",
    "burgundy": "#7A1F2B",
    "teal": "#0E6B6B",
    "panel": "#FBF8F1",
    "rule": "#C8BFA8",
    "strip": "#EFE9DA",
}

DEJAVU_DIR = Path("/usr/share/fonts/truetype/dejavu")


@dataclass(frozen=True)
class StoryPanel:
    """Represents a single story card in the 2x3 broadsheet grid."""

    kicker: str
    headline: str
    body: str
    is_lead: bool = False


STATS_STRIP_TEXT = (
    "Bitcoin below $50,000, first time since Aug 2024  •  "
    "Crypto fear index at a record low 4/100  •  "
    "Kyiv struck a fourth straight day  •  "
    "Five killed in fire at Russia's Sarov nuclear centre"
)

STORY_PANELS: tuple[StoryPanel, ...] = (
    StoryPanel(
        is_lead=True,
        kicker="UKRAINE • KYIV",
        headline="Kyiv hit for a fourth straight day as ballistic missiles rain down",
        body=(
            "Russian forces attacked Kyiv again on Friday evening with ballistic missiles, "
            "the fourth straight day of strikes on the capital. Two people were killed and "
            "ten injured in Friday's attacks, which followed a day of mourning declared by "
            "Mayor Vitali Klitschko. The UN human rights mission called the three days of "
            "daytime strikes some of the most intense on Kyiv since 2022; at least 20 people "
            "have been killed in the capital in that span, and the German embassy and "
            "National Opera House were damaged."
        ),
    ),
    StoryPanel(
        kicker="MARKETS • CRYPTO",
        headline="Bitcoin sinks below $50,000 as encryption fears trigger a rout",
        body=(
            "Bitcoin fell below $50,000 on Friday for the first time since August 2024, "
            "trading as low as about $48,700 in its worst week since November 2022 — down "
            "roughly 15–18% on the week. The sell-off accelerated after the US National "
            "Security Agency warned on Wednesday that AI-company discoveries could affect "
            "encryption in use today. Officials say there is no immediate threat and no "
            "attack has been shown; the Crypto Fear and Greed Index hit a record low of "
            "4 out of 100."
        ),
    ),
    StoryPanel(
        kicker="LEBANON • BEIRUT",
        headline="Grenade wounds three soldiers as Hezbollah's 'day of rage' grips Beirut",
        body=(
            "A grenade and gunfire wounded three Lebanese soldiers patrolling near a "
            "Hezbollah protest by Beirut's airport road on Friday, the army said. It was "
            "the fourth consecutive day of protests after the government referred an "
            "explosives-smuggling case against 13 people to court on 1 December. Thirteen "
            "people were arrested and five soldiers wounded in the week's unrest; one "
            "soldier died on Tuesday after being hit by a car."
        ),
    ),
    StoryPanel(
        kicker="RUSSIA • SAROV",
        headline="Fire at Russia's Sarov nuclear research centre kills five",
        body=(
            "A fire at Russia's largest nuclear research centre in Sarov killed five "
            "workers. Officials said there was no radiation risk. Moscow said the blast "
            "happened during explosives testing."
        ),
    ),
    StoryPanel(
        kicker="BUSINESS • MUMBAI",
        headline="India's central bank lifts its repo rate to 6% to tame inflation",
        body=(
            "The Reserve Bank of India raised its policy repo rate by 50 basis points to "
            "6% in a move to tame inflation."
        ),
    ),
    StoryPanel(
        kicker="POLITICS • WASHINGTON",
        headline="Ex-Trump adviser John Bolton jailed for six months over classified files",
        body=(
            "Former Trump adviser John Bolton was sentenced to six months in prison for "
            "keeping classified documents. Separately, President Trump defended Nvidia "
            "chief Jensen Huang a day after the chip boss was grilled by senators, and "
            "Vice President Vance met Qatari and Emirati officials to coordinate outreach "
            "to Iran."
        ),
    ),
)

FOOTER_BRIEFS: tuple[tuple[str, str], ...] = (
    ("CHINA • BEIJING", "North Korea's Kim Jong Un concludes his state visit to China and heads home. (KCNA)"),
    ("HORN OF AFRICA", "The UN appeals for $2.8 billion in aid to tackle hunger and famine risk."),
    ("CHESS • WORLD CHAMPIONSHIP", "Game 9 ends in a draw; Sindarov holds a two-point lead over Gukesh."),
)


def font(filename: str, size: int) -> ImageFont.FreeTypeFont:
    """Load a TrueType font from the system DejaVu directory."""
    return ImageFont.truetype(str(DEJAVU_DIR / filename), size=size)


def wrap_paragraph(
    canvas: ImageDraw.ImageDraw,
    text: str,
    text_font: ImageFont.FreeTypeFont,
    max_width: int,
) -> list[str]:
    """Word-wrap text to fit within max_width pixels."""
    lines: list[str] = []
    line_buf = ""
    for token in text.split():
        trial = token if not line_buf else f"{line_buf} {token}"
        if canvas.textlength(trial, font=text_font) <= max_width:
            line_buf = trial
        else:
            if line_buf:
                lines.append(line_buf)
            line_buf = token
    if line_buf:
        lines.append(line_buf)
    return lines


def center_text(
    canvas: ImageDraw.ImageDraw,
    y_pos: float,
    text: str,
    text_font: ImageFont.FreeTypeFont,
    color: str,
) -> None:
    """Draw horizontally centered text on the 1024px canvas."""
    text_w = canvas.textlength(text, font=text_font)
    canvas.text(((CANVAS_SIZE - text_w) / 2, y_pos), text, font=text_font, fill=color)


def draw_masthead(canvas: ImageDraw.ImageDraw) -> None:
    """Draw the broadsheet masthead, edition tags, and date rule."""
    f_title = font("DejaVuSerif-Bold.ttf", 44)
    f_meta = font("DejaVuSans-Bold.ttf", 12)
    f_date = font("DejaVuSans-Bold.ttf", 14)

    canvas.text((MARGIN_X, 36), "GLOBAL EDITION", font=f_meta, fill=PALETTE["navy"])
    center_text(canvas, 18, "WORLD NEWS", f_title, PALETTE["navy"])
    right_label = "VERIFIED BRIEF"
    right_w = canvas.textlength(right_label, font=f_meta)
    canvas.text((CANVAS_SIZE - MARGIN_X - right_w, 36), right_label, font=f_meta, fill=PALETTE["navy"])

    canvas.line([(MARGIN_X, 72), (CANVAS_SIZE - MARGIN_X, 72)], fill=PALETTE["navy"], width=2)
    canvas.line([(MARGIN_X, 76), (CANVAS_SIZE - MARGIN_X, 76)], fill=PALETTE["rule"], width=1)
    center_text(canvas, 80, "Saturday, 5 December 2026", f_date, PALETTE["navy"])
    canvas.line([(MARGIN_X, 102), (CANVAS_SIZE - MARGIN_X, 102)], fill=PALETTE["rule"], width=1)


def draw_stats_strip(canvas: ImageDraw.ImageDraw) -> int:
    """Draw the two-line stats strip and return the y-coordinate below it."""
    top = 106
    height = 40
    canvas.rectangle([MARGIN_X, top, CANVAS_SIZE - MARGIN_X, top + height], fill=PALETTE["strip"])
    f_stats = font("DejaVuSans-Bold.ttf", 11)
    parts = STATS_STRIP_TEXT.split("  •  ")
    split_idx = len(parts) // 2
    center_text(canvas, top + 5, "  •  ".join(parts[:split_idx]), f_stats, PALETTE["navy"])
    center_text(canvas, top + 22, "  •  ".join(parts[split_idx:]), f_stats, PALETTE["navy"])
    canvas.line(
        [(MARGIN_X, top + height + 2), (CANVAS_SIZE - MARGIN_X, top + height + 2)],
        fill=PALETTE["navy"],
        width=2,
    )
    return top + height + 10


def draw_story_panel(
    canvas: ImageDraw.ImageDraw,
    panel: StoryPanel,
    x: int,
    y: int,
    width: int,
    height: int,
) -> None:
    """Render a single story panel with accent bar, kicker, headline, and body."""
    canvas.rectangle([x, y, x + width, y + height], fill=PALETTE["panel"], outline=PALETTE["rule"], width=1)
    accent_color = PALETTE["burgundy"] if panel.is_lead else PALETTE["teal"]
    canvas.rectangle([x, y, x + width, y + 6], fill=accent_color)

    pad_x = x + 14
    inner_w = width - 28
    cursor_y = y + 14

    f_kicker = font("DejaVuSans-Bold.ttf", 12)
    f_chip = font("DejaVuSans-Bold.ttf", 11)
    f_headline = font("DejaVuSerif-Bold.ttf", 17)

    if panel.is_lead:
        chip_label = "LEAD STORY"
        chip_w = int(canvas.textlength(chip_label, font=f_chip)) + 14
        canvas.rectangle([pad_x, cursor_y, pad_x + chip_w, cursor_y + 19], fill=PALETTE["burgundy"])
        canvas.text((pad_x + 7, cursor_y + 3), chip_label, font=f_chip, fill=PALETTE["panel"])
        canvas.text((pad_x + chip_w + 10, cursor_y + 2), panel.kicker, font=f_kicker, fill=PALETTE["burgundy"])
    else:
        canvas.text((pad_x, cursor_y + 2), panel.kicker, font=f_kicker, fill=PALETTE["teal"])

    cursor_y += 26
    for hl_line in wrap_paragraph(canvas, panel.headline, f_headline, inner_w):
        canvas.text((pad_x, cursor_y), hl_line, font=f_headline, fill=PALETTE["navy"])
        cursor_y += 21

    cursor_y += 6
    avail_h = (y + height - 8) - cursor_y
    chosen_font = font("DejaVuSans.ttf", 15)
    chosen_lh = 20
    chosen_lines = wrap_paragraph(canvas, panel.body, chosen_font, inner_w)

    if len(chosen_lines) * chosen_lh > avail_h:
        for sz, lh in ((14, 18), (13, 17)):
            cand_font = font("DejaVuSans.ttf", sz)
            cand_lines = wrap_paragraph(canvas, panel.body, cand_font, inner_w)
            chosen_font, chosen_lh, chosen_lines = cand_font, lh, cand_lines
            if len(cand_lines) * lh <= avail_h:
                break

    for line in chosen_lines:
        if cursor_y + chosen_lh <= y + height - 6:
            canvas.text((pad_x, cursor_y), line, font=chosen_font, fill=PALETTE["body"])
            cursor_y += chosen_lh


def draw_footer(canvas: ImageDraw.ImageDraw, footer_top: int) -> None:
    """Draw the bottom one-liner news strips."""
    canvas.line([(MARGIN_X, footer_top), (CANVAS_SIZE - MARGIN_X, footer_top)], fill=PALETTE["navy"], width=2)
    f_kicker = font("DejaVuSans-Bold.ttf", 12)
    f_body = font("DejaVuSans.ttf", 12)
    fy = footer_top + 10

    for kicker, summary in FOOTER_BRIEFS:
        prefix = f"{kicker} — "
        prefix_w = canvas.textlength(prefix, font=f_kicker)
        canvas.text((MARGIN_X, fy), prefix, font=f_kicker, fill=PALETTE["teal"])

        first_line: list[str] = []
        overflow: list[str] = []
        used_w = prefix_w
        wrapped = False
        for word in summary.split():
            step_w = canvas.textlength(word + " ", font=f_body)
            if not wrapped and used_w + step_w <= CONTENT_WIDTH:
                first_line.append(word)
                used_w += step_w
            else:
                wrapped = True
                overflow.append(word)

        canvas.text((MARGIN_X + prefix_w, fy), " ".join(first_line), font=f_body, fill=PALETTE["body"])
        fy += 18
        if overflow:
            for extra in wrap_paragraph(canvas, " ".join(overflow), f_body, CONTENT_WIDTH):
                canvas.text((MARGIN_X, fy), extra, font=f_body, fill=PALETTE["body"])
                fy += 18
        fy += 5


def render(out_path: str | Path = "entry.png") -> None:
    """Render the complete 1024x1024 broadsheet PNG."""
    image = Image.new("RGB", (CANVAS_SIZE, CANVAS_SIZE), PALETTE["ivory"])
    canvas = ImageDraw.Draw(image)

    draw_masthead(canvas)
    grid_top = draw_stats_strip(canvas)
    footer_top = 934

    col_gap = 16
    row_gap = 12
    panel_w = (CONTENT_WIDTH - col_gap) // 2
    total_grid_h = footer_top - grid_top - 10 - 2 * row_gap
    # Give Row 0 (lead + crypto) extra room for 15pt body text and trim Row 2 excess whitespace.
    row_heights = (total_grid_h // 3 + 26, total_grid_h // 3, total_grid_h - 2 * (total_grid_h // 3) - 26)
    row_tops = (
        grid_top,
        grid_top + row_heights[0] + row_gap,
        grid_top + row_heights[0] + row_heights[1] + 2 * row_gap,
    )

    for idx, panel in enumerate(STORY_PANELS):
        col = idx % 2
        row = idx // 2
        px = MARGIN_X + col * (panel_w + col_gap)
        draw_story_panel(canvas, panel, px, row_tops[row], panel_w, row_heights[row])

    draw_footer(canvas, footer_top)
    image.save(out_path, format="PNG", optimize=True)


if __name__ == "__main__":
    target = os.environ.get("DRAW_OUT", "entry.png")
    render(target)
