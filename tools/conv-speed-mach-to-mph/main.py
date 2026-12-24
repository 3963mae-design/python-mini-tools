import argparse

FACTOR = 767.269148175

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert speed from mach to mph.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in mach")
    args = p.parse_args()
    print(f"{args.value:g} mach = {convert(args.value):.6g} mph")

if __name__ == "__main__":
    main()
