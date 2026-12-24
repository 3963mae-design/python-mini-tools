import argparse

FACTOR = 0.0009765625

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert data size from mib to gib.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in mib")
    args = p.parse_args()
    print(f"{args.value:g} mib = {convert(args.value):.6g} gib")

if __name__ == "__main__":
    main()
