import argparse

FACTOR = 0.0277777777778

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert length from inch to yd.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in inch")
    args = p.parse_args()
    print(f"{args.value:g} inch = {convert(args.value):.6g} yd")

if __name__ == "__main__":
    main()
