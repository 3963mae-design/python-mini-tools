import argparse

FACTOR = 1.57473044418e-07

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert mass from mg to st.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in mg")
    args = p.parse_args()
    print(f"{args.value:g} mg = {convert(args.value):.6g} st")

if __name__ == "__main__":
    main()
