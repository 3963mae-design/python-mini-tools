import argparse, sys

def main():
    p = argparse.ArgumentParser(description="Remove all numeric digits from input text.")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    print(''.join(c for c in text if not c.isdigit()), end='')

if __name__ == "__main__":
    main()
