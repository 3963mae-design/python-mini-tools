import argparse, sys

def main():
    p = argparse.ArgumentParser(description="Hex encoder/decoder.")
    p.add_argument("mode", choices=["encode", "decode"])
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    s = (args.text if args.text is not None else sys.stdin.read()).strip()
    if args.mode == "encode":
        print(s.encode("utf-8").hex())
    else:
        print(bytes.fromhex(s.replace(" ", "")).decode("utf-8"))

if __name__ == "__main__":
    main()
