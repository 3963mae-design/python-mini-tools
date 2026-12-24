import argparse, sys

def main():
    p = argparse.ArgumentParser(description="Apply the Atbash mirror cipher to ASCII letters.")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    out=[]
    for c in text:
        if 'a'<=c<='z': out.append(chr(219-ord(c)))
        elif 'A'<=c<='Z': out.append(chr(155-ord(c)))
        else: out.append(c)
    print(''.join(out), end='')

if __name__ == "__main__":
    main()
