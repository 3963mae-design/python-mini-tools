import argparse

FACTOR = 0.000621371192237

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert length from m to mi.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in m")
    args = p.parse_args()
    print(f"{args.value:g} m = {convert(args.value):.6g} mi")

if __name__ == "__main__":
    main()
