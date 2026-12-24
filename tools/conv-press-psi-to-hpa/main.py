import argparse

FACTOR = 68.94757

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert pressure from psi to hpa.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in psi")
    args = p.parse_args()
    print(f"{args.value:g} psi = {convert(args.value):.6g} hpa")

if __name__ == "__main__":
    main()
