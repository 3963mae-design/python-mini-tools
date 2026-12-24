import argparse

FACTOR = 0.00211337853146

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert volume from ml to pt.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in ml")
    args = p.parse_args()
    print(f"{args.value:g} ml = {convert(args.value):.6g} pt")

if __name__ == "__main__":
    main()
