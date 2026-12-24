import argparse

FACTOR = 7.50063755419

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert pressure from kpa to torr.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in kpa")
    args = p.parse_args()
    print(f"{args.value:g} kpa = {convert(args.value):.6g} torr")

if __name__ == "__main__":
    main()
