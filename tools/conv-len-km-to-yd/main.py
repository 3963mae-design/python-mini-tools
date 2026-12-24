import argparse

FACTOR = 1093.61329834

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert length from km to yd.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in km")
    args = p.parse_args()
    print(f"{args.value:g} km = {convert(args.value):.6g} yd")

if __name__ == "__main__":
    main()
