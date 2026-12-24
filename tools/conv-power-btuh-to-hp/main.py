import argparse

FACTOR = 0.000393014778471

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert power from btuh to hp.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in btuh")
    args = p.parse_args()
    print(f"{args.value:g} btuh = {convert(args.value):.6g} hp")

if __name__ == "__main__":
    main()
