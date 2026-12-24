import argparse

FACTOR = 1.024

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert data size from kib to kb.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in kib")
    args = p.parse_args()
    print(f"{args.value:g} kib = {convert(args.value):.6g} kb")

if __name__ == "__main__":
    main()
