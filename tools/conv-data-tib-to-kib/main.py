import argparse

FACTOR = 1073741824

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert data size from tib to kib.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in tib")
    args = p.parse_args()
    print(f"{args.value:g} tib = {convert(args.value):.6g} kib")

if __name__ == "__main__":
    main()
