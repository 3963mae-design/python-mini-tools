import argparse

FACTOR = 1000

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert energy from kj to j.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in kj")
    args = p.parse_args()
    print(f"{args.value:g} kj = {convert(args.value):.6g} j")

if __name__ == "__main__":
    main()
