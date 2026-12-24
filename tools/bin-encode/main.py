import argparse, sys

def main():
    p = argparse.ArgumentParser(description="Convert text characters to 8-bit binary strings.")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    print(' '.join(format(b, '08b') for b in text.encode('utf-8')))

if __name__ == "__main__":
    main()
