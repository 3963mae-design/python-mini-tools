import argparse

FACTOR = 1e-06

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert area from sqm to sqkm.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in sqm")
    args = p.parse_args()
    print(f"{args.value:g} sqm = {convert(args.value):.6g} sqkm")

if __name__ == "__main__":
    main()
