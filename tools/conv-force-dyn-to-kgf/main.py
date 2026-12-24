import argparse

FACTOR = 1.01971621298e-06

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert force from dyn to kgf.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in dyn")
    args = p.parse_args()
    print(f"{args.value:g} dyn = {convert(args.value):.6g} kgf")

if __name__ == "__main__":
    main()
