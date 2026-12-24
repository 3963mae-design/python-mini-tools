import argparse, sys

def main():
    p = argparse.ArgumentParser(description="Repeat input text N times (default 3).")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    print(text * 3, end='')

if __name__ == "__main__":
    main()
