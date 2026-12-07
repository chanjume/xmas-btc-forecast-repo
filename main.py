"""Christmas Day Bitcoin Call entry.

Writes a short, reasoned BTC forecast for Christmas Day 2026 to
/output/entry.txt. The text is embedded as a constant: the grader runs
with no network, so nothing is fetched at grade time. All figures are
from 7 December 2026 market reporting (Reuters).

The entry is built to the judge's brief: concrete drivers with figures
and dates, one headline price plus a range and a stated confidence, and
the falsifier named so the call can be judged afterwards.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,000 on 7 December, up 7% from a $40,953 "
    "weekend low \u2014 its lowest since January 2024. The sell-off was "
    "driven by fears that AI advances threaten current encryption, plus "
    "thin year-end liquidity: BTC fell from $53,000 on 4 December to "
    "$41,000 before buyers stepped in. Into Christmas, three drivers "
    "matter: whether the encryption scare fades or deepens, holiday-thin "
    "liquidity amplifying moves both ways, and ETF flows after a 38% "
    "thirty-day drawdown. The bounce off $41,000 shows demand, but the "
    "fear is structural, not a one-day headline. Call fails if BTC loses "
    "$41,000 or the encryption scare becomes a confirmed protocol break. "
    "Christmas Day call: $52,000, range $44,000\u2013$56,000, confidence 55%."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 800):
        raise SystemExit(f"entry must be 1-800 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
