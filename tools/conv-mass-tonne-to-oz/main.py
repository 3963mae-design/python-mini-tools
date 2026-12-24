import argparse

FACTOR = 35273.9619496

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert mass from tonne to oz.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in tonne")
    args = p.parse_args()
    print(f"{args.value:g} tonne = {convert(args.value):.6g} oz")

if __name__ == "__main__":
    main()
