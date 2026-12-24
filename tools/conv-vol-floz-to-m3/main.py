import argparse

FACTOR = 2.95735e-05

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert volume from floz to m3.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in floz")
    args = p.parse_args()
    print(f"{args.value:g} floz = {convert(args.value):.6g} m3")

if __name__ == "__main__":
    main()
