import argparse

FACTOR = 0.0166666666667

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert time from min to hr.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in min")
    args = p.parse_args()
    print(f"{args.value:g} min = {convert(args.value):.6g} hr")

if __name__ == "__main__":
    main()
