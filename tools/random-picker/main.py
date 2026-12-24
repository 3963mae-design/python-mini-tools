import argparse, random, sys

def main():
    p = argparse.ArgumentParser(description="Randomly pick items from a list.")
    p.add_argument("items", nargs="*")
    p.add_argument("-n", "--count", type=int, default=1)
    args = p.parse_args()
    items = args.items if args.items else [ln.strip() for ln in sys.stdin.read().splitlines() if ln.strip()]
    if not items:
        raise SystemExit("No items provided.")
    for choice in random.sample(items, k=min(args.count, len(items))):
        print(choice)

if __name__ == "__main__":
    main()
