import argparse

FACTOR = 9.86923266716

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert pressure from mpa to atm.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in mpa")
    args = p.parse_args()
    print(f"{args.value:g} mpa = {convert(args.value):.6g} atm")

if __name__ == "__main__":
    main()
