import argparse, base64, sys

def main():
    p = argparse.ArgumentParser(description="Base64 encoder/decoder.")
    p.add_argument("mode", choices=["encode", "decode"])
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    data = (args.text if args.text is not None else sys.stdin.read()).encode("utf-8")
    if args.mode == "encode":
        print(base64.b64encode(data).decode("ascii"))
    else:
        print(base64.b64decode(data).decode("utf-8"))

if __name__ == "__main__":
    main()
