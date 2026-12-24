import argparse

FACTOR = 2.11337853146

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert volume from l to pt.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in l")
    args = p.parse_args()
    print(f"{args.value:g} l = {convert(args.value):.6g} pt")

if __name__ == "__main__":
    main()
