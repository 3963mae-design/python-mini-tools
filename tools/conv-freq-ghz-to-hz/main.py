import argparse

FACTOR = 1000000000

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert frequency from ghz to hz.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in ghz")
    args = p.parse_args()
    print(f"{args.value:g} ghz = {convert(args.value):.6g} hz")

if __name__ == "__main__":
    main()
