import argparse

FACTOR = 1000

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert power from kw to w.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in kw")
    args = p.parse_args()
    print(f"{args.value:g} kw = {convert(args.value):.6g} w")

if __name__ == "__main__":
    main()
