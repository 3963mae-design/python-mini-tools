import argparse

FACTOR = 10

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert length from cm to mm.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in cm")
    args = p.parse_args()
    print(f"{args.value:g} cm = {convert(args.value):.6g} mm")

if __name__ == "__main__":
    main()
