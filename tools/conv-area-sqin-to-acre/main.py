import argparse

FACTOR = 1.59422507907e-07

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert area from sqin to acre.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in sqin")
    args = p.parse_args()
    print(f"{args.value:g} sqin = {convert(args.value):.6g} acre")

if __name__ == "__main__":
    main()
