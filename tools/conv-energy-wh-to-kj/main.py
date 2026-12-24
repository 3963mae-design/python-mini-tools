import argparse

FACTOR = 3.6

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert energy from wh to kj.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in wh")
    args = p.parse_args()
    print(f"{args.value:g} wh = {convert(args.value):.6g} kj")

if __name__ == "__main__":
    main()
