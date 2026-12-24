import argparse

FACTOR = 0.0416666666667

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert time from hr to day.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in hr")
    args = p.parse_args()
    print(f"{args.value:g} hr = {convert(args.value):.6g} day")

if __name__ == "__main__":
    main()
