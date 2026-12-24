import argparse

FACTOR = 1.05668814914

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert volume from l to qt.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in l")
    args = p.parse_args()
    print(f"{args.value:g} l = {convert(args.value):.6g} qt")

if __name__ == "__main__":
    main()
