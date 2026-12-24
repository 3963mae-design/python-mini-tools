import argparse, sys

def main():
    p = argparse.ArgumentParser(description="Split text roughly into one sentence per line.")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    import re
    print('\n'.join(s.strip() for s in re.split(r'(?<=[.!?])\s+', text) if s.strip()))

if __name__ == "__main__":
    main()
