import argparse, random, sys
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description="Sort lines with various strategies.")
    p.add_argument("file", nargs="?", help="Input file (or stdin)")
    p.add_argument("--mode", choices=["alpha", "numeric", "length", "shuffle"], default="alpha")
    p.add_argument("--reverse", action="store_true")
    args = p.parse_args()
    lines = (Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()).splitlines()
    if args.mode == "alpha":
        lines.sort(reverse=args.reverse)
    elif args.mode == "numeric":
        lines.sort(key=lambda x: float(x.strip()), reverse=args.reverse)
    elif args.mode == "length":
        lines.sort(key=len, reverse=args.reverse)
    else:
        random.shuffle(lines)
    print("\n".join(lines))

if __name__ == "__main__":
    main()
