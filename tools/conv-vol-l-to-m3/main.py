import argparse

FACTOR = 0.001

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert volume from l to m3.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in l")
    args = p.parse_args()
    print(f"{args.value:g} l = {convert(args.value):.6g} m3")

if __name__ == "__main__":
    main()
