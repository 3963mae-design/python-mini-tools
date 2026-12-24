import argparse

FACTOR = 0.0624999669785

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert volume from cup to gal.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in cup")
    args = p.parse_args()
    print(f"{args.value:g} cup = {convert(args.value):.6g} gal")

if __name__ == "__main__":
    main()
