import argparse

FACTOR = 860.420650096

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert energy from wh to cal.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in wh")
    args = p.parse_args()
    print(f"{args.value:g} wh = {convert(args.value):.6g} cal")

if __name__ == "__main__":
    main()
