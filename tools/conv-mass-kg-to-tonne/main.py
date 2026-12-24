import argparse

FACTOR = 0.001

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert mass from kg to tonne.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in kg")
    args = p.parse_args()
    print(f"{args.value:g} kg = {convert(args.value):.6g} tonne")

if __name__ == "__main__":
    main()
