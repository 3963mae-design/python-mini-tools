import argparse

FACTOR = 1.94384617179

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert speed from mps to knot.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in mps")
    args = p.parse_args()
    print(f"{args.value:g} mps = {convert(args.value):.6g} knot")

if __name__ == "__main__":
    main()
