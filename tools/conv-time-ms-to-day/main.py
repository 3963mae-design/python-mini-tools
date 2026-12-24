import argparse

FACTOR = 1.15740740741e-08

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert time from ms to day.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in ms")
    args = p.parse_args()
    print(f"{args.value:g} ms = {convert(args.value):.6g} day")

if __name__ == "__main__":
    main()
