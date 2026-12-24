import argparse

FACTOR = 2.29568411387e-05

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert area from sqft to acre.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in sqft")
    args = p.parse_args()
    print(f"{args.value:g} sqft = {convert(args.value):.6g} acre")

if __name__ == "__main__":
    main()
