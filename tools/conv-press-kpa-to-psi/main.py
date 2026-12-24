import argparse

FACTOR = 0.145037743897

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert pressure from kpa to psi.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in kpa")
    args = p.parse_args()
    print(f"{args.value:g} kpa = {convert(args.value):.6g} psi")

if __name__ == "__main__":
    main()
