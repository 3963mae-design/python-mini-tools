import argparse

FACTOR = 0.745699872

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert power from hp to kw.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in hp")
    args = p.parse_args()
    print(f"{args.value:g} hp = {convert(args.value):.6g} kw")

if __name__ == "__main__":
    main()
