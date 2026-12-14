"""Write the funniest oversleeping excuse to entry.txt.

Deterministic and dependency-free: the same line, byte for byte, on every
run. The gate reads ``/output/entry.txt`` as UTF-8 text of 1-120
characters; for a local run, point ``OUTPUT_DIR`` somewhere writable.
"""

import os
from pathlib import Path

# The joke in one beat: the snooze button clocked in for overtime, so
# staying in bed was not laziness -- it was management. Concrete,
# rhythmic, and it lands on the first reading.
LINE = "My snooze button filed for overtime, so I stayed in bed to supervise its work."


def validated_line() -> str:
    """Return LINE after checking it fits the 1-120 character gate."""
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(LINE)}")
    if not LINE.isascii() or "\n" in LINE or LINE != LINE.strip():
        raise ValueError("entry must be a single trimmed ASCII line")
    return LINE


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write exact UTF-8 bytes (no trailing newline) so repeated runs are
    # byte-identical regardless of platform newline translation.
    (output_dir / "entry.txt").write_bytes(validated_line().encode("utf-8"))


if __name__ == "__main__":
    main()
