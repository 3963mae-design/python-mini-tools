import argparse

FACTOR = 0.00291545189504

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert speed from mps to mach.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in mps")
    args = p.parse_args()
    print(f"{args.value:g} mps = {convert(args.value):.6g} mach")

if __name__ == "__main__":
    main()
