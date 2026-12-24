import argparse

FACTOR = 1000000

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert power from mw to w.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in mw")
    args = p.parse_args()
    print(f"{args.value:g} mw = {convert(args.value):.6g} w")

if __name__ == "__main__":
    main()
