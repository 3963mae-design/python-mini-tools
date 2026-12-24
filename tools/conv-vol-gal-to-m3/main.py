import argparse

FACTOR = 0.00378541

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert volume from gal to m3.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in gal")
    args = p.parse_args()
    print(f"{args.value:g} gal = {convert(args.value):.6g} m3")

if __name__ == "__main__":
    main()
