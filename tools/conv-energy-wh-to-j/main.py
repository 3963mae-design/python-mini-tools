import argparse

FACTOR = 3600

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert energy from wh to j.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in wh")
    args = p.parse_args()
    print(f"{args.value:g} wh = {convert(args.value):.6g} j")

if __name__ == "__main__":
    main()
