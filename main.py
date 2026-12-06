#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open: write one forecast line (at most 140 characters).

Stdlib only, deterministic: the same line on every run. Writes to
/output/entry.txt, falling back to ./entry.txt when /output is unavailable.
"""

from pathlib import Path

LINE = (
    "2027: eggs at $15 a dozen, a card declined for $8 of milk, "
    "and a mother telling her kid, 'Cereal is dinner now.'"
)


def main() -> None:
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError("forecast line must be 1 to 140 characters")
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
