import argparse

FACTOR = 0.0145037743897

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert pressure from hpa to psi.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in hpa")
    args = p.parse_args()
    print(f"{args.value:g} hpa = {convert(args.value):.6g} psi")

if __name__ == "__main__":
    main()
