import argparse

FACTOR = 0.000694444444444

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert time from min to day.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in min")
    args = p.parse_args()
    print(f"{args.value:g} min = {convert(args.value):.6g} day")

if __name__ == "__main__":
    main()
