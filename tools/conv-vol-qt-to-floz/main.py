import argparse

FACTOR = 32.0000338141

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert volume from qt to floz.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in qt")
    args = p.parse_args()
    print(f"{args.value:g} qt = {convert(args.value):.6g} floz")

if __name__ == "__main__":
    main()
