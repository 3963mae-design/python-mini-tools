import argparse

FACTOR = 1.68780839895

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert speed from knot to fps.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in knot")
    args = p.parse_args()
    print(f"{args.value:g} knot = {convert(args.value):.6g} fps")

if __name__ == "__main__":
    main()
