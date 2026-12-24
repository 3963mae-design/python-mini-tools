import argparse

FACTOR = 2.24808943871e-06

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert force from dyn to lbf.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in dyn")
    args = p.parse_args()
    print(f"{args.value:g} dyn = {convert(args.value):.6g} lbf")

if __name__ == "__main__":
    main()
