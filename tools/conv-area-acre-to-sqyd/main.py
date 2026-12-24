import argparse

FACTOR = 4840

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert area from acre to sqyd.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in acre")
    args = p.parse_args()
    print(f"{args.value:g} acre = {convert(args.value):.6g} sqyd")

if __name__ == "__main__":
    main()
