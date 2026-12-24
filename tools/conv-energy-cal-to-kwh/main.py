import argparse

FACTOR = 1.16222222222e-06

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert energy from cal to kwh.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in cal")
    args = p.parse_args()
    print(f"{args.value:g} cal = {convert(args.value):.6g} kwh")

if __name__ == "__main__":
    main()
