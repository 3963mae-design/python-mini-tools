import argparse, sys

def main():
    p = argparse.ArgumentParser(description="Print the first 10 lines of input text.")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    print('\n'.join(text.splitlines()[:10]))

if __name__ == "__main__":
    main()
