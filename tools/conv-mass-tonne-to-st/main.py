import argparse

FACTOR = 157.473044418

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert mass from tonne to st.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in tonne")
    args = p.parse_args()
    print(f"{args.value:g} tonne = {convert(args.value):.6g} st")

if __name__ == "__main__":
    main()
