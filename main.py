import os
from pathlib import Path

LINE = (
    "My phone at 1% is a bouncer: Maps, the camera and Mom get turned "
    "away, but the 'Low Battery' pop-up keeps VIP access till closing time."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
