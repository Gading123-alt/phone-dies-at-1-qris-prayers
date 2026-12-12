"""One line about a phone dying at 1%, written where the grader
collects it: MAKEFUN_OUTPUT_DIR when set, /output otherwise."""

import os
from pathlib import Path

LINE = (
    "At 1%, my phone skipped my goodbye text, turned on its flashlight, "
    "and died lighting my way to the charger I'd left in the other room."
)


def run() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    entry = out / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    entry.chmod(0o644)


if __name__ == "__main__":
    run()
