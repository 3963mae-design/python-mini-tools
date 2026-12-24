import argparse

FACTOR = 2544.43358056

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert power from hp to btuh.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in hp")
    args = p.parse_args()
    print(f"{args.value:g} hp = {convert(args.value):.6g} btuh")

if __name__ == "__main__":
    main()
