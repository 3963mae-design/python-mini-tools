import argparse

FACTOR = 0.592484313161

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert speed from fps to knot.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in fps")
    args = p.parse_args()
    print(f"{args.value:g} fps = {convert(args.value):.6g} knot")

if __name__ == "__main__":
    main()
