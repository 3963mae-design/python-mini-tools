import argparse

FACTOR = 0.514444

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert speed from knot to mps.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in knot")
    args = p.parse_args()
    print(f"{args.value:g} knot = {convert(args.value):.6g} mps")

if __name__ == "__main__":
    main()
