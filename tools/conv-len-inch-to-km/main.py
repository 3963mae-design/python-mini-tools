import argparse

FACTOR = 2.54e-05

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert length from inch to km.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in inch")
    args = p.parse_args()
    print(f"{args.value:g} inch = {convert(args.value):.6g} km")

if __name__ == "__main__":
    main()
