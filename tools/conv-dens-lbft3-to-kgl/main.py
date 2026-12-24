import argparse

FACTOR = 0.016018463

def main():
    p = argparse.ArgumentParser(description="Convert density from lbft3 to kgL.")
    p.add_argument("value", type=float, nargs="?", default=1.0)
    args = p.parse_args()
    print(f"{args.value:g} lbft3 = {args.value * FACTOR:.6g} kgL")

if __name__ == "__main__":
    main()
