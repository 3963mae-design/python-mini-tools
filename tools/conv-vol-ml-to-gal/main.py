import argparse

FACTOR = 0.000264172176858

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert volume from ml to gal.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in ml")
    args = p.parse_args()
    print(f"{args.value:g} ml = {convert(args.value):.6g} gal")

if __name__ == "__main__":
    main()
