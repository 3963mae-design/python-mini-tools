import argparse

FACTOR = 304.8

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert length from ft to mm.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in ft")
    args = p.parse_args()
    print(f"{args.value:g} ft = {convert(args.value):.6g} mm")

if __name__ == "__main__":
    main()
