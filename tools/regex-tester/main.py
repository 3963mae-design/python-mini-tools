import argparse, re, sys

def main():
    p = argparse.ArgumentParser(description="Test a regex pattern against input text.")
    p.add_argument("pattern")
    p.add_argument("text", nargs="?", help="Text to search (or stdin)")
    p.add_argument("-i", "--ignore-case", action="store_true")
    args = p.parse_args()
    flags = re.IGNORECASE if args.ignore_case else 0
    text = args.text if args.text is not None else sys.stdin.read()
    matches = list(re.finditer(args.pattern, text, flags))
    print(f"Matches: {len(matches)}")
    for idx, m in enumerate(matches, 1):
        print(f"  {idx}. [{m.start()}:{m.end()}] {m.group(0)!r} groups={m.groups()}")

if __name__ == "__main__":
    main()
