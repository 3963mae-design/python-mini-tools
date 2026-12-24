import argparse

FACTOR = 3.41214163513

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert power from w to btuh.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in w")
    args = p.parse_args()
    print(f"{args.value:g} w = {convert(args.value):.6g} btuh")

if __name__ == "__main__":
    main()
