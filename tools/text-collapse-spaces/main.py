import argparse, sys

def main():
    p = argparse.ArgumentParser(description="Collapse consecutive spaces into single spaces.")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    import re
    print(re.sub(r'[ \t]+', ' ', text), end='')

if __name__ == "__main__":
    main()
