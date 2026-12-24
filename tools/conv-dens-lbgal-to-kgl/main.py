import argparse

FACTOR = 0.119826427

def main():
    p = argparse.ArgumentParser(description="Convert density from lbgal to kgL.")
    p.add_argument("value", type=float, nargs="?", default=1.0)
    args = p.parse_args()
    print(f"{args.value:g} lbgal = {args.value * FACTOR:.6g} kgL")

if __name__ == "__main__":
    main()
