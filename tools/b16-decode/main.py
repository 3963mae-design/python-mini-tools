import argparse, sys

def main():
    p = argparse.ArgumentParser(description="Decode Base16 text back to UTF-8.")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    import base64
    print(base64.b16decode(text.strip()).decode())

if __name__ == "__main__":
    main()
