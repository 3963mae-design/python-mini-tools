import argparse

FACTOR = 239.005736138

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert energy from kj to cal.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in kj")
    args = p.parse_args()
    print(f"{args.value:g} kj = {convert(args.value):.6g} cal")

if __name__ == "__main__":
    main()
