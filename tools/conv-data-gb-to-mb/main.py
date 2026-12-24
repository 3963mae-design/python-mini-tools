import argparse

FACTOR = 1000

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert data size from gb to mb.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in gb")
    args = p.parse_args()
    print(f"{args.value:g} gb = {convert(args.value):.6g} mb")

if __name__ == "__main__":
    main()
