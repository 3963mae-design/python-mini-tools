import argparse, html, sys

def main():
    p = argparse.ArgumentParser(description="HTML entity escaper/unescaper.")
    p.add_argument("mode", choices=["escape", "unescape"])
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    print(html.escape(text) if args.mode == "escape" else html.unescape(text))

if __name__ == "__main__":
    main()
