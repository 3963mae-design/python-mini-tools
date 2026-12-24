import argparse

FACTOR = 0.0352739619496

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert mass from g to oz.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in g")
    args = p.parse_args()
    print(f"{args.value:g} g = {convert(args.value):.6g} oz")

if __name__ == "__main__":
    main()
