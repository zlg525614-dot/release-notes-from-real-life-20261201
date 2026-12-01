#!/usr/bin/env python3
"""Emit a single-line real-life release note to /output/entry.txt and stdout."""

import os
from pathlib import Path

CHANGELOG_LINE = (
    "v2.4.1 — perf(crosswalk): Added 4-step courtesy jog and brief palm wave "
    "for idling sedans; crossing time reduced by 0.0 seconds."
)

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(f"{CHANGELOG_LINE}\n", encoding="utf-8")
    os.chmod(OUTPUT_FILE, 0o644)
    print(CHANGELOG_LINE)


if __name__ == "__main__":
    main()
