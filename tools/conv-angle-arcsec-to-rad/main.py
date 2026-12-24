import argparse

FACTOR = 4.8481368111e-06

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert angle from arcsec to rad.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in arcsec")
    args = p.parse_args()
    print(f"{args.value:g} arcsec = {convert(args.value):.6g} rad")

if __name__ == "__main__":
    main()
