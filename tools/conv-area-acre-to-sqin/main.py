import argparse

FACTOR = 6272640

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert area from acre to sqin.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in acre")
    args = p.parse_args()
    print(f"{args.value:g} acre = {convert(args.value):.6g} sqin")

if __name__ == "__main__":
    main()
