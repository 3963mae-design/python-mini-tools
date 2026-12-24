import argparse, sys
from pathlib import Path

def count_text(text: str) -> dict:
    lines = text.splitlines()
    words = text.split()
    chars = len(text)
    chars_no_ws = sum(len(w) for w in words)
    read_min = round(len(words) / 200.0, 2)
    return {"lines": len(lines), "words": len(words), "chars": chars, "chars_no_ws": chars_no_ws, "read_min": read_min}

def main():
    p = argparse.ArgumentParser(description="Count lines, words, chars, and estimated reading time.")
    p.add_argument("file", nargs="?", help="Input file path (reads stdin if omitted)")
    args = p.parse_args()
    text = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    for k, v in count_text(text).items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    main()
