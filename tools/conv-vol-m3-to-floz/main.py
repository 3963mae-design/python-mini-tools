import argparse

FACTOR = 33814.0565033

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert volume from m3 to floz.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in m3")
    args = p.parse_args()
    print(f"{args.value:g} m3 = {convert(args.value):.6g} floz")

if __name__ == "__main__":
    main()
