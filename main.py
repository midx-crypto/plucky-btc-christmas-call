"""Christmas Day Bitcoin Call entry.

Writes one short, evidence-based Bitcoin forecast to /output/entry.txt.
"""
import os

TEXT = """Bitcoin trades near $47,100 on Dec 7, up 7.9% on Dec 6, its best day since Feb 6, after crashing to $40,900 on Dec 5. The selloff was flow-driven: spot ETFs lost $1.80B in the week to Dec 4, after a record $6.2B November outflow, and a Dec 3 quantum scare drove $715.6M of one-day redemptions. Yet cumulative ETF inflows still stand at $49.5B, and $116M of shorts liquidated in an hour on Dec 6: capitulation, then snap-back. Into Christmas, two forces matter: whether ETF redemptions slow, and the Fed's Dec 9 decision, with a 25bp hike priced at about 95%. A hike with no dovish turn caps risk; a pause in outflows lets the bounce extend. Call: $52,000 on Christmas Day, range $44,000-$58,000, confidence 55%. Wrong if ETF outflows exceed $1B in the week to Dec 19 or BTC closes below $40,000."""

OUTPUT_PATH = "/output/entry.txt"
REQUIRED_MARKERS = ("$52,000", "$44,000-$58,000", "55%")


def main():
    for marker in REQUIRED_MARKERS:
        if marker not in TEXT:
            raise SystemExit(f"entry text is missing {marker}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TEXT)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        if f.read() != TEXT:
            raise SystemExit("written entry.txt does not match TEXT")

if __name__ == "__main__":
    main()
