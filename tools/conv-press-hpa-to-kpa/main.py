import argparse

FACTOR = 0.1

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert pressure from hpa to kpa.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in hpa")
    args = p.parse_args()
    print(f"{args.value:g} hpa = {convert(args.value):.6g} kpa")

if __name__ == "__main__":
    main()
