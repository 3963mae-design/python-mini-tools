import argparse

FACTOR = 62.4279620336

def main():
    p = argparse.ArgumentParser(description="Convert density from gcm3 to lbft3.")
    p.add_argument("value", type=float, nargs="?", default=1.0)
    args = p.parse_args()
    print(f"{args.value:g} gcm3 = {args.value * FACTOR:.6g} lbft3")

if __name__ == "__main__":
    main()
