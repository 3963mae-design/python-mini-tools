import argparse

FACTOR = 0.0166666666667

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert angle from arcsec to arcmin.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in arcsec")
    args = p.parse_args()
    print(f"{args.value:g} arcsec = {convert(args.value):.6g} arcmin")

if __name__ == "__main__":
    main()
