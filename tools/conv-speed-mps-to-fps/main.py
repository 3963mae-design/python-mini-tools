import argparse

FACTOR = 3.28083989501

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert speed from mps to fps.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in mps")
    args = p.parse_args()
    print(f"{args.value:g} mps = {convert(args.value):.6g} fps")

if __name__ == "__main__":
    main()
