"""Phone dies at 1%: its warning popup covers the one thing you need.

The phone is the antagonist here. It does its job perfectly at the
worst second, hiding the driver's plate behind 'Low Battery', and
the second beat is that it dies still protecting that secret.
"""

import os
from pathlib import Path

LINE = (
    "At 11:47 my phone hit 1%, spent its last strength popping "
    "'Low Battery' over my driver's plate and died protecting me "
    "from knowing it."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line is {len(LINE)} characters, gate is 140")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
