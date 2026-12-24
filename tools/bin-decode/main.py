import argparse, sys

def main():
    p = argparse.ArgumentParser(description="Decode space-separated 8-bit binary strings to UTF-8 text.")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    print(bytes(int(tok, 2) for tok in text.split()).decode('utf-8'))

if __name__ == "__main__":
    main()
