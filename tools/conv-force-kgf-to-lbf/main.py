import argparse

FACTOR = 2.20462262941

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert force from kgf to lbf.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in kgf")
    args = p.parse_args()
    print(f"{args.value:g} kgf = {convert(args.value):.6g} lbf")

if __name__ == "__main__":
    main()
