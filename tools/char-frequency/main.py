import argparse, sys
from collections import Counter
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description="Character frequency counter.")
    p.add_argument("text", nargs="?", help="Text to inspect (or stdin)")
    p.add_argument("-n", "--top", type=int, default=20, help="Top N characters")
    p.add_argument("--ignore-case", action="store_true")
    p.add_argument("--ignore-ws", action="store_true")
    args = p.parse_args()
    s = args.text if args.text is not None else sys.stdin.read()
    if args.ignore_case:
        s = s.lower()
    if args.ignore_ws:
        s = "".join(ch for ch in s if not ch.isspace())
    counts = Counter(s).most_common(args.top)
    total = sum(counts[i][1] for i in range(len(counts))) or 1
    for ch, cnt in counts:
        label = repr(ch)
        print(f"{label:>6}: {cnt:5d} ({cnt / total * 100:5.1f}%)")

if __name__ == "__main__":
    main()
