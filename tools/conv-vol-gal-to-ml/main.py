import argparse

FACTOR = 3785.41

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert volume from gal to ml.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in gal")
    args = p.parse_args()
    print(f"{args.value:g} gal = {convert(args.value):.6g} ml")

if __name__ == "__main__":
    main()
