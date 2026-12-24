import argparse

FACTOR = 1760

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert length from mi to yd.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in mi")
    args = p.parse_args()
    print(f"{args.value:g} mi = {convert(args.value):.6g} yd")

if __name__ == "__main__":
    main()
