import argparse

FACTOR = 0.453592368444

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert force from lbf to kgf.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in lbf")
    args = p.parse_args()
    print(f"{args.value:g} lbf = {convert(args.value):.6g} kgf")

if __name__ == "__main__":
    main()
