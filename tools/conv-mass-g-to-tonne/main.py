import argparse

FACTOR = 1e-06

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert mass from g to tonne.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in g")
    args = p.parse_args()
    print(f"{args.value:g} g = {convert(args.value):.6g} tonne")

if __name__ == "__main__":
    main()
