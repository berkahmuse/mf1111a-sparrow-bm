"""Write the funniest oversleeping excuse to entry.txt."""

import os
from pathlib import Path

LINE = "My snooze button filed for overtime, so I stayed in bed to supervise its work."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
