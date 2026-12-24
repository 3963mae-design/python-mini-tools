import argparse

FACTOR = 0.000247105381467

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert area from sqm to acre.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in sqm")
    args = p.parse_args()
    print(f"{args.value:g} sqm = {convert(args.value):.6g} acre")

if __name__ == "__main__":
    main()
