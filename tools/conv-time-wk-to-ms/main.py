import argparse

FACTOR = 604800000

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert time from wk to ms.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in wk")
    args = p.parse_args()
    print(f"{args.value:g} wk = {convert(args.value):.6g} ms")

if __name__ == "__main__":
    main()
