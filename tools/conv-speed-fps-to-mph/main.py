import argparse

FACTOR = 0.681818181818

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert speed from fps to mph.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in fps")
    args = p.parse_args()
    print(f"{args.value:g} fps = {convert(args.value):.6g} mph")

if __name__ == "__main__":
    main()
