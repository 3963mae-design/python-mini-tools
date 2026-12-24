import argparse, codecs, sys

def main():
    p = argparse.ArgumentParser(description="ROT13 encoder/decoder.")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    print(codecs.encode(text, "rot_13"))

if __name__ == "__main__":
    main()
