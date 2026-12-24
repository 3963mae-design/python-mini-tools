import argparse

FACTOR = 101.971621298

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert force from kn to kgf.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in kn")
    args = p.parse_args()
    print(f"{args.value:g} kn = {convert(args.value):.6g} kgf")

if __name__ == "__main__":
    main()
