import argparse, hashlib, sys
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description="Compute cryptographic hashes.")
    p.add_argument("algo", choices=["md5", "sha1", "sha256", "sha512"])
    p.add_argument("--file", help="Path to file to hash")
    p.add_argument("text", nargs="?", help="Text to hash (or stdin)")
    args = p.parse_args()
    h = hashlib.new(args.algo)
    if args.file:
        h.update(Path(args.file).read_bytes())
    else:
        data = args.text if args.text is not None else sys.stdin.read()
        h.update(data.encode("utf-8"))
    print(h.hexdigest())

if __name__ == "__main__":
    main()
