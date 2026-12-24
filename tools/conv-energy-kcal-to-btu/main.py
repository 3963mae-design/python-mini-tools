import argparse

FACTOR = 3.96565124258

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert energy from kcal to btu.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in kcal")
    args = p.parse_args()
    print(f"{args.value:g} kcal = {convert(args.value):.6g} btu")

if __name__ == "__main__":
    main()
