import argparse

FACTOR = 0.0312499669785

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert volume from floz to qt.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in floz")
    args = p.parse_args()
    print(f"{args.value:g} floz = {convert(args.value):.6g} qt")

if __name__ == "__main__":
    main()
