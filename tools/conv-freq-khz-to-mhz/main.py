import argparse

FACTOR = 0.001

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert frequency from khz to mhz.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in khz")
    args = p.parse_args()
    print(f"{args.value:g} khz = {convert(args.value):.6g} mhz")

if __name__ == "__main__":
    main()
