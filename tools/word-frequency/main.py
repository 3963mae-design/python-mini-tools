import argparse, re, sys
from collections import Counter
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description="Word frequency counter.")
    p.add_argument("file", nargs="?", help="File path (or stdin)")
    p.add_argument("-n", "--top", type=int, default=15)
    args = p.parse_args()
    text = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    words = re.findall(r"[a-zA-Z0-9']+", text.lower())
    for w, c in Counter(words).most_common(args.top):
        print(f"{w:20s} {c}")

if __name__ == "__main__":
    main()
