import argparse, hashlib, sys

def main():
    p = argparse.ArgumentParser(description="Compute the BLAKE2S hex digest of text or stdin.")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    data = (args.text if args.text is not None else sys.stdin.read()).encode("utf-8")
    print(hashlib.new("blake2s", data).hexdigest())

if __name__ == "__main__":
    main()
