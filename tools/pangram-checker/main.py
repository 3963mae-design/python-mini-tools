import argparse, string, sys

def main():
    p = argparse.ArgumentParser(description="Check if text is a pangram.")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = (args.text if args.text is not None else sys.stdin.read()).lower()
    missing = sorted(set(string.ascii_lowercase) - set(text))
    if not missing:
        print("Pangram: True")
    else:
        print(f"Pangram: False (missing: {''.join(missing)})")
        sys.exit(1)

if __name__ == "__main__":
    main()
