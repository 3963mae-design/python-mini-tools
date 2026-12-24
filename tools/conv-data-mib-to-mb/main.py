import argparse

FACTOR = 1.048576

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert data size from mib to mb.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in mib")
    args = p.parse_args()
    print(f"{args.value:g} mib = {convert(args.value):.6g} mb")

if __name__ == "__main__":
    main()
