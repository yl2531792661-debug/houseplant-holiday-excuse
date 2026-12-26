"""My Houseplant Died, One Sentence: Its Funniest Excuse.

Angles drafted:
1. I died of thirst, but make it sound like a protest.
2. You left me with a neighbour, a sticky note and optimism — two of those wilted by Tuesday.
3. I didn't die on your holiday; I simply stopped watering myself out of respect for the schedule you left on the fridge.

Winner: Angle 3. The fridge schedule is the concrete guilty detail, and 'out of respect' gives the plant wounded dignity instead of a plain complaint.
"""

import os
from pathlib import Path

# Final line; respect for the fridge schedule is the plant's wounded dignity.
ENTRY = "I didn't die on your holiday; I simply stopped watering myself out of respect for the schedule you left on the fridge."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1 to 200 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
