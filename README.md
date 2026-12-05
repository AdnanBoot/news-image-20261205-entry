[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/AdnanBoot/news-image-20261205-entry/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/AdnanBoot/news-image-20261205-entry/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# World News — Saturday, 5 December 2026

A deterministic 1024×1024 broadsheet summary of world news for **Saturday, 5 December 2026**, built for the [make.fun news-image-20261205](https://make.fun/bounty/news-image-20261205) competition.

## Design & Palette

Rendered with Pillow using system DejaVu Serif Bold (masthead & headlines) and DejaVu Sans (body & kickers) in a 2-column × 3-row broadsheet grid with a masthead, stats strip, and footer news briefs:

- **Ivory background**: `#F7F2E7`
- **Panel surface**: `#FBF8F1` (rules `#C8BFA8`, stats strip `#EFE9DA`)
- **Ink navy**: `#14264C` (body `#1C2B47`)
- **Lead story burgundy**: `#7A1F2B`
- **Secondary story teal**: `#0E6B6B`

## Research & Verification

All headlines, figures, and hedged wording were cross-checked on 5 December 2026 against independent reporting from **Reuters**, **WSJ**, **Investopedia**, **Barron's**, **CoinDesk**, **Decrypt**, **Al Jazeera** (via Ground News), **Devdiscourse/Reuters**, **Drop Site News**, and **Jagran Josh**.

## Running

Re-render `entry.png` deterministically (requires Python 3 + Pillow and system DejaVu fonts):

```bash
python3 draw.py
```

Verify `entry.png` against `EXPECTED_SHA256` and copy it to `MAKEFUN_OUTPUT_DIR` (defaults to `/output`, Python standard library only):

```bash
MAKEFUN_OUTPUT_DIR=/tmp/news05_out python3 main.py
```
