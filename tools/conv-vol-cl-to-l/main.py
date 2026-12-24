import argparse

FACTOR = 0.01

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert volume from cl to l.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in cl")
    args = p.parse_args()
    print(f"{args.value:g} cl = {convert(args.value):.6g} l")

if __name__ == "__main__":
    main()
