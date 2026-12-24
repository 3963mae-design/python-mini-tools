import argparse

FACTOR = 1e-08

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert area from sqcm to ha.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in sqcm")
    args = p.parse_args()
    print(f"{args.value:g} sqcm = {convert(args.value):.6g} ha")

if __name__ == "__main__":
    main()
