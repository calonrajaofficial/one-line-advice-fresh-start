"""One Line, Anyone: Advice for a Fresh Start — entrypoint.

Writes a single line of advice for someone starting over to /output/entry.txt.

Line (113/120 chars): a concrete action for today, spoken kindly, with a
specific insight about beginning again — you don't start from nothing,
you start from who you already were when you were brave.
"""

import os

LINE = "Call one person who believed in you before all this, and ask them to remind you who you were when you were brave."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line must be 1..120 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    assert LINE.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        back = f.read()
    assert back == LINE, "round-trip mismatch"
    assert not back.endswith("\n"), "no trailing newline allowed"


if __name__ == "__main__":
    main()
