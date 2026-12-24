import argparse

FACTOR = 0.06894757

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert pressure from psi to bar.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in psi")
    args = p.parse_args()
    print(f"{args.value:g} psi = {convert(args.value):.6g} bar")

if __name__ == "__main__":
    main()
