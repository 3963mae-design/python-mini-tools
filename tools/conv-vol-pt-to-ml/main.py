import argparse

FACTOR = 473.176

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert volume from pt to ml.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in pt")
    args = p.parse_args()
    print(f"{args.value:g} pt = {convert(args.value):.6g} ml")

if __name__ == "__main__":
    main()
