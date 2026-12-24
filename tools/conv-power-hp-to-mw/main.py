import argparse

FACTOR = 0.000745699872

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert power from hp to mw.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in hp")
    args = p.parse_args()
    print(f"{args.value:g} hp = {convert(args.value):.6g} mw")

if __name__ == "__main__":
    main()
