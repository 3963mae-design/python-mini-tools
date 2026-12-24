import argparse

FACTOR = 0.00130332361516

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert speed from mph to mach.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in mph")
    args = p.parse_args()
    print(f"{args.value:g} mph = {convert(args.value):.6g} mach")

if __name__ == "__main__":
    main()
