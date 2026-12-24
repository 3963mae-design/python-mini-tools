import argparse

FACTOR = 1.024e-09

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert data size from kib to tb.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in kib")
    args = p.parse_args()
    print(f"{args.value:g} kib = {convert(args.value):.6g} tb")

if __name__ == "__main__":
    main()
