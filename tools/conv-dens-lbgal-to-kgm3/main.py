import argparse

FACTOR = 119.826427

def main():
    p = argparse.ArgumentParser(description="Convert density from lbgal to kgm3.")
    p.add_argument("value", type=float, nargs="?", default=1.0)
    args = p.parse_args()
    print(f"{args.value:g} lbgal = {args.value * FACTOR:.6g} kgm3")

if __name__ == "__main__":
    main()
