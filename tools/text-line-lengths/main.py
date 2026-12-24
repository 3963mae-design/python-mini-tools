import argparse, sys

def main():
    p = argparse.ArgumentParser(description="Show max, min, and average line length.")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    ls=[len(ln) for ln in text.splitlines()]
    print(f'lines={len(ls)} min={min(ls,default=0)} max={max(ls,default=0)} avg={sum(ls)/len(ls):.2f}' if ls else 'lines=0')

if __name__ == "__main__":
    main()
