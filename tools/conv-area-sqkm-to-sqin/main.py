import argparse

FACTOR = 1550003100.01

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert area from sqkm to sqin.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in sqkm")
    args = p.parse_args()
    print(f"{args.value:g} sqkm = {convert(args.value):.6g} sqin")

if __name__ == "__main__":
    main()
