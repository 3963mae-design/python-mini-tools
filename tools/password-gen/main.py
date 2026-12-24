import argparse, secrets, string

def main():
    p = argparse.ArgumentParser(description="Secure random password generator.")
    p.add_argument("-l", "--length", type=int, default=16)
    p.add_argument("-n", "--count", type=int, default=1)
    p.add_argument("--no-symbols", action="store_true")
    args = p.parse_args()
    alphabet = string.ascii_letters + string.digits + ("" if args.no_symbols else "!@#$%^&*()-_=+")
    for _ in range(args.count):
        print("".join(secrets.choice(alphabet) for _ in range(args.length)))

if __name__ == "__main__":
    main()
