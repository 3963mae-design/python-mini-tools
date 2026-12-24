import argparse, sys

def main():
    p = argparse.ArgumentParser(description="Decode URL-safe Base64 text.")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    import base64
    s=text.strip()
    print(base64.urlsafe_b64decode(s+'='*(-len(s)%4)).decode())

if __name__ == "__main__":
    main()
