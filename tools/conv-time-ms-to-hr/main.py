import argparse

FACTOR = 2.77777777778e-07

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert time from ms to hr.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in ms")
    args = p.parse_args()
    print(f"{args.value:g} ms = {convert(args.value):.6g} hr")

if __name__ == "__main__":
    main()
