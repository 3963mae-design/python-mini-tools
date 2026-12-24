import argparse, uuid

def main():
    p = argparse.ArgumentParser(description="Generate UUIDv4 values.")
    p.add_argument("-n", "--count", type=int, default=1)
    p.add_argument("--upper", action="store_true")
    args = p.parse_args()
    for _ in range(args.count):
        val = str(uuid.uuid4())
        print(val.upper() if args.upper else val)

if __name__ == "__main__":
    main()
