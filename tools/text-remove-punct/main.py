import argparse, sys

def main():
    p = argparse.ArgumentParser(description="Remove ASCII punctuation characters from input text.")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    import string
    tbl=str.maketrans('','',string.punctuation)
    print(text.translate(tbl), end='')

if __name__ == "__main__":
    main()
