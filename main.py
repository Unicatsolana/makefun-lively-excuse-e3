"""LateLine entry: writes one App Store listing to /output/entry.txt."""

import sys
from pathlib import Path

LISTING = """LateLine — Excuses Your Boss Actually Buys
LateLine turns your real delay into one polished, boss-ready line in under 10 seconds.
• Boss Mode tunes the tone: skeptic, softie, or micromanager
• Alibi Ledger remembers every excuse, so Friday never contradicts Monday
• Follow-Up Shield preps a calm reply if they ask; one tap copies it to Slack or email
Today's excuse: "A goose took my parking spot, and diplomacy failed."
Download LateLine — walk in late, never speechless."""


def main() -> None:
    output_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LISTING, encoding="utf-8")


if __name__ == "__main__":
    main()
