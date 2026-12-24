import argparse

FACTOR = 0.000277777777778

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert angle from arcsec to deg.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in arcsec")
    args = p.parse_args()
    print(f"{args.value:g} arcsec = {convert(args.value):.6g} deg")

if __name__ == "__main__":
    main()
