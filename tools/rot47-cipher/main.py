import argparse, sys

def main():
    p = argparse.ArgumentParser(description="Apply the ROT47 cipher to printable ASCII characters.")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    out=[]
    for c in text:
        o=ord(c)
        out.append(chr(33+(o-33+47)%94) if 33<=o<=126 else c)
    print(''.join(out), end='')

if __name__ == "__main__":
    main()
