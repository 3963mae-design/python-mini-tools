import argparse

FACTOR = 1.01325

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert pressure from atm to bar.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in atm")
    args = p.parse_args()
    print(f"{args.value:g} atm = {convert(args.value):.6g} bar")

if __name__ == "__main__":
    main()
