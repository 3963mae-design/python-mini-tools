import argparse, random

def main():
    p = argparse.ArgumentParser(description="Flip virtual coins.")
    p.add_argument("-n", "--count", type=int, default=1)
    args = p.parse_args()
    flips = [random.choice(["Heads", "Tails"]) for _ in range(args.count)]
    if args.count <= 20:
        print(" ".join(flips))
    print(f"Heads: {flips.count('Heads')} | Tails: {flips.count('Tails')}")

if __name__ == "__main__":
    main()
