import argparse, re, sys

PATTERN = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")

def main():
    p = argparse.ArgumentParser(description="Extract IPv4 addresses from text or stdin.")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    for match in PATTERN.findall(text):
        print(match)

if __name__ == "__main__":
    main()
