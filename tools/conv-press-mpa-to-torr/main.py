import argparse

FACTOR = 7500.63755419

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert pressure from mpa to torr.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in mpa")
    args = p.parse_args()
    print(f"{args.value:g} mpa = {convert(args.value):.6g} torr")

if __name__ == "__main__":
    main()
