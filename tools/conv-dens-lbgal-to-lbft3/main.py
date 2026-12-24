import argparse

FACTOR = 7.48051963537

def main():
    p = argparse.ArgumentParser(description="Convert density from lbgal to lbft3.")
    p.add_argument("value", type=float, nargs="?", default=1.0)
    args = p.parse_args()
    print(f"{args.value:g} lbgal = {args.value * FACTOR:.6g} lbft3")

if __name__ == "__main__":
    main()
