import argparse, re, sys

PATTERN = re.compile(r"\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\b")

def main():
    p = argparse.ArgumentParser(description="Extract UUID strings from text or stdin.")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    for match in PATTERN.findall(text):
        print(match)

if __name__ == "__main__":
    main()
