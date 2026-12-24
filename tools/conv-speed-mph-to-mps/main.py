import argparse

FACTOR = 0.44704

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert speed from mph to mps.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in mph")
    args = p.parse_args()
    print(f"{args.value:g} mph = {convert(args.value):.6g} mps")

if __name__ == "__main__":
    main()
