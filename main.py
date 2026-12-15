"""Funniest 3 AM Trading Bot Status Line entry.

Writes one overnight status ping, in the voice of a trading bot that has
been watching a flat market for hours, to /output/entry.txt.
"""

import os

# The line is built as an alert first: a timestamp a half-asleep human can
# scan, then the overnight story in one breath (six dead hours, one sudden
# move), the damage as a number, and a bot-only punchline to close.
STATUS_LINE = (
    "3:07 AM, boss: BTC did nothing for six hours, then chose violence "
    "the second I blinked. Down 4%. I don't even have eyelids."
)


def main() -> None:
    line = STATUS_LINE
    assert 1 <= len(line) <= 140, f"status line is {len(line)} characters"
    assert line.strip(), "status line must not be only whitespace"
    assert "\n" not in line, "status line must be a single line"
    assert len(line.encode("utf-8")) <= 140, "status line exceeds 140 bytes"

    os.makedirs("/output", exist_ok=True)
    # Write bytes directly so no platform newline translation can
    # smuggle a second line into the graded file.
    with open("/output/entry.txt", "wb") as handle:
        handle.write(line.encode("utf-8"))


if __name__ == "__main__":
    main()
