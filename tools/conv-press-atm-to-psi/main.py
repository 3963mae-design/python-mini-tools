import argparse

FACTOR = 14.6959494004

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert pressure from atm to psi.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in atm")
    args = p.parse_args()
    print(f"{args.value:g} atm = {convert(args.value):.6g} psi")

if __name__ == "__main__":
    main()
