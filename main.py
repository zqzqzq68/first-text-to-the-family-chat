"""Write Mom's first-ever text message to the grader's output file."""

import os
from pathlib import Path

LINE = (
    "HI LOVE, IT'S MOM. WHY IS IT SHOUTING? ALSO, I ACCIDENTALLY TOLD "
    "THE FAMILY CHAT ABOUT YOUR RASH. SORRY. LOVE, MOM"
)


def main() -> None:
    # The gate takes 1-120 characters and rejects a blank line, so fail
    # loudly here rather than hand the judge an invalid entry.
    if not LINE.strip() or not 1 <= len(LINE) <= 120:
        raise ValueError(f"entry line is {len(LINE)} characters, outside 1-120")
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
