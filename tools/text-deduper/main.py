import argparse, sys
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description="Deduplicate lines preserving order.")
    p.add_argument("file", nargs="?", help="Input file (or stdin)")
    p.add_argument("--ignore-case", action="store_true")
    args = p.parse_args()
    lines = (Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()).splitlines()
    seen = set()
    for line in lines:
        key = line.lower() if args.ignore_case else line
        if key not in seen:
            seen.add(key)
            print(line)

if __name__ == "__main__":
    main()
