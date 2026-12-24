import argparse

FACTOR = 10763910.4167

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert area from sqkm to sqft.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in sqkm")
    args = p.parse_args()
    print(f"{args.value:g} sqkm = {convert(args.value):.6g} sqft")

if __name__ == "__main__":
    main()
