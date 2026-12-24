import argparse

FACTOR = 0.00635029318

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert mass from st to tonne.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in st")
    args = p.parse_args()
    print(f"{args.value:g} st = {convert(args.value):.6g} tonne")

if __name__ == "__main__":
    main()
