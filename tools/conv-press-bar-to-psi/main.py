import argparse

FACTOR = 14.5037743897

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert pressure from bar to psi.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in bar")
    args = p.parse_args()
    print(f"{args.value:g} bar = {convert(args.value):.6g} psi")

if __name__ == "__main__":
    main()
