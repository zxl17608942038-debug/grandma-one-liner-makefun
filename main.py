"""Entry for make.fun: Grandma's Funniest One-Liner."""
import os
from pathlib import Path

LINE = 'Come for soup, darling; leave with leftovers, life advice, and a container I expect back washed.'

def write_entry():
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    write_entry()
