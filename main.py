"""Write one fridge complaint to /output/entry.txt.

Deterministic, no network, no packages: the same line every run.
"""

import os
import sys

LINE = (
    "You open me at 2 AM, stare, and sigh. I hold your leftovers, "
    "your secrets, and a lemon from March. One of us has standards."
)


def main() -> int:
    if not 1 <= len(LINE) <= 139 or "\n" in LINE or LINE != LINE.strip():
        print("line must be one trimmed line of 1..139 characters", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {destination} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
