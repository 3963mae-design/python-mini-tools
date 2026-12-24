import argparse, re, sys

PATTERN = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")

def main():
    p = argparse.ArgumentParser(description="Extract email addresses from text or stdin.")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    for match in PATTERN.findall(text):
        print(match)

if __name__ == "__main__":
    main()
