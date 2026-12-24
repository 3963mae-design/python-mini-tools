import argparse, sys

def main():
    p = argparse.ArgumentParser(description="Reverse text by chars, words, or lines.")
    p.add_argument("--mode", choices=["chars", "words", "lines"], default="chars")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    if args.mode == "chars":
        print(text[::-1])
    elif args.mode == "words":
        print(" ".join(reversed(text.split())))
    else:
        print("\n".join(reversed(text.splitlines())))

if __name__ == "__main__":
    main()
