"""Grandma one-liner entry: one line, under 120 characters."""
import os
from pathlib import Path

ENTRY = (
    "Come for soup, darling; leave with leftovers, life advice, "
    "and a container I expect back washed."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
