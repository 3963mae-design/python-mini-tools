import argparse, sys

def main():
    p = argparse.ArgumentParser(description="Join multiple lines into a single space-separated line.")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    print(' '.join(ln.strip() for ln in text.splitlines() if ln.strip()))

if __name__ == "__main__":
    main()
