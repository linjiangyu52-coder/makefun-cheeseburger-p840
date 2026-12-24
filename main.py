"""One-Line Cheeseburger Recipe: a griddle-timed classic in 155 chars.

The angle is timing, not steam: a thin 45g patty gets 40 seconds a
side on the griddle for crisp edges, salt goes on while it is hot,
American cheese melts over the top, and the soft toasted bun closes
around pickles, onion, ketchup and mustard -- the classic fast-food
build, in cooking order, on one line.
"""

import os
import sys

LINE = (
    "Griddle a 45g beef patty 40s a side till crisp-edged, salt, "
    "melt American cheese on top, close in a soft toasted bun with "
    "pickles, onion, ketchup, mustard."
)

MAX_CHARS = 160
REQUIRED = ("bun", "patty", "cheese")


def check(line: str) -> str:
    """Return the line if it passes the gate, else raise ValueError."""
    if not line.strip():
        raise ValueError("line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over {MAX_CHARS}")
    missing = [word for word in REQUIRED if word not in line.lower()]
    if missing:
        raise ValueError(f"line is missing: {', '.join(missing)}")
    return line


def write_entry(path: str = "/output/entry.txt") -> str:
    line = check(LINE)
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return line


def main(argv: list[str]) -> int:
    path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    line = write_entry(path)
    print(line)
    print(f"[{len(line)} chars, gate ok -> {path}]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
