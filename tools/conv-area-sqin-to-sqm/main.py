import argparse

FACTOR = 0.00064516

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert area from sqin to sqm.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in sqin")
    args = p.parse_args()
    print(f"{args.value:g} sqin = {convert(args.value):.6g} sqm")

if __name__ == "__main__":
    main()
