import argparse

FACTOR = 1341.02208884

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert power from mw to hp.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in mw")
    args = p.parse_args()
    print(f"{args.value:g} mw = {convert(args.value):.6g} hp")

if __name__ == "__main__":
    main()
