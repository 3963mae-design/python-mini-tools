import argparse

FACTOR = 1e-12

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert data size from b to tb.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in b")
    args = p.parse_args()
    print(f"{args.value:g} b = {convert(args.value):.6g} tb")

if __name__ == "__main__":
    main()
