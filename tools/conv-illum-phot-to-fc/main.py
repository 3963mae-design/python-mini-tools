import argparse

FACTOR = 929.030401442

def main():
    p = argparse.ArgumentParser(description="Convert illuminance from phot to fc.")
    p.add_argument("value", type=float, nargs="?", default=1.0)
    args = p.parse_args()
    print(f"{args.value:g} phot = {args.value * FACTOR:.6g} fc")

if __name__ == "__main__":
    main()
