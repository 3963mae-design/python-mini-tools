import argparse

FACTOR = 0.000308641975309

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert angle from arcsec to grad.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in arcsec")
    args = p.parse_args()
    print(f"{args.value:g} arcsec = {convert(args.value):.6g} grad")

if __name__ == "__main__":
    main()
