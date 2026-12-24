import argparse

FACTOR = 1234.8

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert speed from mach to kph.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in mach")
    args = p.parse_args()
    print(f"{args.value:g} mach = {convert(args.value):.6g} kph")

if __name__ == "__main__":
    main()
