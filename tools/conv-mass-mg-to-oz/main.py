import argparse

FACTOR = 3.52739619496e-05

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert mass from mg to oz.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in mg")
    args = p.parse_args()
    print(f"{args.value:g} mg = {convert(args.value):.6g} oz")

if __name__ == "__main__":
    main()
