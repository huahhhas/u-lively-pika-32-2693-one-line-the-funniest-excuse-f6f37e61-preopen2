# SPDX-License-Identifier: MIT
"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single funny excuse line to ``entry.txt`` in the output
directory (``MAKEFUN_OUTPUT_DIR`` when set, else ``/output``).

The bounty asks for one line of at most 160 characters; the sealed
scorer accepts 1-500 characters of UTF-8 text. This program validates
its own line against the stricter bounty gate before writing: a single
line, a single sentence, and 1-160 characters.
"""

import os
from pathlib import Path

# The excuse: the snooze button as an overtime-filing employee, the bed
# as the manager who approved it, and staying horizontal as a legal
# obligation -- three escalating beats in one sentence, 121 characters.
LINE = (
    "Sorry I'm late: my snooze button filed for overtime, "
    "my bed approved it, and I was legally required to remain horizontal."
)


def validate(line: str) -> str:
    """Return the line if it passes the gate, else raise ValueError."""
    if line != line.strip() or not line:
        raise ValueError("line must be non-empty with no surrounding space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} characters, gate is 1-160")
    terminators = [ch for ch in line if ch in ".!?"]
    if len(terminators) != 1 or line[-1] not in ".!?":
        raise ValueError("line must be a single sentence")
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)}-character excuse to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
