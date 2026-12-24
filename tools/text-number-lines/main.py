import argparse, sys

def main():
    p = argparse.ArgumentParser(description="Prefix every line of input text with its line number.")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    for i, ln in enumerate(text.splitlines(), 1): print(f'{i:4d}: {ln}')

if __name__ == "__main__":
    main()
