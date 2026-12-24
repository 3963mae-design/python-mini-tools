import argparse, secrets

def main():
    p = argparse.ArgumentParser(description="Generate secure random tokens.")
    p.add_argument("--mode", choices=["hex", "urlsafe"], default="urlsafe")
    p.add_argument("-b", "--bytes", type=int, default=24)
    p.add_argument("-n", "--count", type=int, default=1)
    args = p.parse_args()
    for _ in range(args.count):
        print(secrets.token_hex(args.bytes) if args.mode == "hex" else secrets.token_urlsafe(args.bytes))

if __name__ == "__main__":
    main()
