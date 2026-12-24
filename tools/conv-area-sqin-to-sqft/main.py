import argparse

FACTOR = 0.00694444444444

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert area from sqin to sqft.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in sqin")
    args = p.parse_args()
    print(f"{args.value:g} sqin = {convert(args.value):.6g} sqft")

if __name__ == "__main__":
    main()
