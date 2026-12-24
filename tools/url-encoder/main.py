import argparse, sys, urllib.parse

def main():
    p = argparse.ArgumentParser(description="URL encode/decode CLI.")
    p.add_argument("mode", choices=["encode", "decode"])
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    print(urllib.parse.quote(text, safe="") if args.mode == "encode" else urllib.parse.unquote(text))

if __name__ == "__main__":
    main()
