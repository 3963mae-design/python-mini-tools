import argparse

FACTOR = 236.588

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert volume from cup to ml.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in cup")
    args = p.parse_args()
    print(f"{args.value:g} cup = {convert(args.value):.6g} ml")

if __name__ == "__main__":
    main()
