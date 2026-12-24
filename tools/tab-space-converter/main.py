import argparse, sys
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description="Convert between tabs and spaces.")
    p.add_argument("mode", choices=["to-spaces", "to-tabs"])
    p.add_argument("-w", "--width", type=int, default=4)
    p.add_argument("file", nargs="?", help="Input file (or stdin)")
    args = p.parse_args()
    text = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    if args.mode == "to-spaces":
        print(text.expandtabs(args.width), end="")
    else:
        print(text.replace(" " * args.width, "\t"), end="")

if __name__ == "__main__":
    main()
