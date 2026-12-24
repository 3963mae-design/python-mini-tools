import argparse

FACTOR = 0.000290888208666

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert angle from arcmin to rad.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in arcmin")
    args = p.parse_args()
    print(f"{args.value:g} arcmin = {convert(args.value):.6g} rad")

if __name__ == "__main__":
    main()
