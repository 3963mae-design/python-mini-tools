import argparse

FACTOR = 1.66666666667e-11

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert frequency from rpm to ghz.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in rpm")
    args = p.parse_args()
    print(f"{args.value:g} rpm = {convert(args.value):.6g} ghz")

if __name__ == "__main__":
    main()
