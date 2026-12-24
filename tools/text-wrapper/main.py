import argparse, sys, textwrap
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description="Wrap text to a target column width.")
    p.add_argument("-w", "--width", type=int, default=72)
    p.add_argument("file", nargs="?", help="Input file (or stdin)")
    args = p.parse_args()
    text = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    for para in text.split("\n\n"):
        print(textwrap.fill(para.strip(), width=args.width))
        print()

if __name__ == "__main__":
    main()
