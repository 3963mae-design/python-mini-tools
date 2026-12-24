import argparse

FACTOR = 9.290304e-08

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert area from sqft to sqkm.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in sqft")
    args = p.parse_args()
    print(f"{args.value:g} sqft = {convert(args.value):.6g} sqkm")

if __name__ == "__main__":
    main()
