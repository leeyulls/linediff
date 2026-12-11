#!/usr/bin/env python3
import argparse, difflib, sys
from pathlib import Path
def diff_texts(text_a: str, text_b: str, name_a: str = "original", name_b: str = "revised", context: int = 3) -> str:
    return "".join(difflib.unified_diff(text_a.splitlines(keepends=True), text_b.splitlines(keepends=True), fromfile=name_a, tofile=name_b, n=context))
def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Offline unified line diff CLI.")
    p.add_argument("original", type=Path); p.add_argument("revised", type=Path); p.add_argument("-c", "--context", type=int, default=3)
    a = p.parse_args(argv)
    out = diff_texts(a.original.read_text("utf-8", errors="replace"), a.revised.read_text("utf-8", errors="replace"), a.original.name, a.revised.name, a.context)
    sys.stdout.write(out if out else "No differences found.\n"); return 1 if out else 0
if __name__ == "__main__": raise SystemExit(main())
