import argparse

FACTOR = 1.66666666667e-05

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert time from ms to min.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in ms")
    args = p.parse_args()
    print(f"{args.value:g} ms = {convert(args.value):.6g} min")

if __name__ == "__main__":
    main()
