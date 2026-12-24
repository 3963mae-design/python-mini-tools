import argparse

FACTOR = 1099.51162778

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert data size from tib to gb.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in tib")
    args = p.parse_args()
    print(f"{args.value:g} tib = {convert(args.value):.6g} gb")

if __name__ == "__main__":
    main()
