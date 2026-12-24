import argparse

FACTOR = 239005.736138

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert energy from mj to cal.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in mj")
    args = p.parse_args()
    print(f"{args.value:g} mj = {convert(args.value):.6g} cal")

if __name__ == "__main__":
    main()
