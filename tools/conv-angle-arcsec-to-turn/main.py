import argparse

FACTOR = 7.71604938272e-07

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert angle from arcsec to turn.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in arcsec")
    args = p.parse_args()
    print(f"{args.value:g} arcsec = {convert(args.value):.6g} turn")

if __name__ == "__main__":
    main()
