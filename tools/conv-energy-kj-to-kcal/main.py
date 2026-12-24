import argparse

FACTOR = 0.239005736138

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert energy from kj to kcal.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in kj")
    args = p.parse_args()
    print(f"{args.value:g} kj = {convert(args.value):.6g} kcal")

if __name__ == "__main__":
    main()
