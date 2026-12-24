import argparse

FACTOR = 1.65343915344e-09

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert time from ms to wk.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in ms")
    args = p.parse_args()
    print(f"{args.value:g} ms = {convert(args.value):.6g} wk")

if __name__ == "__main__":
    main()
