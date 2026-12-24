import argparse

FACTOR = 6.4516e-10

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert area from sqin to sqkm.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in sqin")
    args = p.parse_args()
    print(f"{args.value:g} sqin = {convert(args.value):.6g} sqkm")

if __name__ == "__main__":
    main()
