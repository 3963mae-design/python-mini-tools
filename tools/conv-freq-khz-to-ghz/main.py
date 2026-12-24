import argparse

FACTOR = 1e-06

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert frequency from khz to ghz.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in khz")
    args = p.parse_args()
    print(f"{args.value:g} khz = {convert(args.value):.6g} ghz")

if __name__ == "__main__":
    main()
