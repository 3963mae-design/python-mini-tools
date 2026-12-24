import argparse

FACTOR = 0.00446428571429

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert mass from oz to st.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in oz")
    args = p.parse_args()
    print(f"{args.value:g} oz = {convert(args.value):.6g} st")

if __name__ == "__main__":
    main()
