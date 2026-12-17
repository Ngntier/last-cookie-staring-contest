# One polite family, one undefended cookie, one necessary sacrifice.
import os
from pathlib import Path

EXCUSE = (
    "I only ate the last Christmas cookie to end the staring "
    "contest everyone else was too polite to win."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
