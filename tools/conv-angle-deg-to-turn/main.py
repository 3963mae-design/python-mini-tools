import argparse

FACTOR = 0.00277777777778

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert angle from deg to turn.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in deg")
    args = p.parse_args()
    print(f"{args.value:g} deg = {convert(args.value):.6g} turn")

if __name__ == "__main__":
    main()
