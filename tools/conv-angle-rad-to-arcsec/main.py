import argparse

FACTOR = 206264.806247

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert angle from rad to arcsec.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in rad")
    args = p.parse_args()
    print(f"{args.value:g} rad = {convert(args.value):.6g} arcsec")

if __name__ == "__main__":
    main()
