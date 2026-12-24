import argparse, sys

def main():
    p = argparse.ArgumentParser(description="Convert text into simple leetspeak (1337).")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    tbl=str.maketrans('aAeEiIoOsStT','443311005577')
    print(text.translate(tbl), end='')

if __name__ == "__main__":
    main()
