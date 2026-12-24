import argparse, sys

def main():
    p = argparse.ArgumentParser(description="Encode text to URL-safe Base64.")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    import base64
    print(base64.urlsafe_b64encode(text.encode()).decode())

if __name__ == "__main__":
    main()
