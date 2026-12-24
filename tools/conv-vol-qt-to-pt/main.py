import argparse

FACTOR = 2.00000211338

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert volume from qt to pt.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in qt")
    args = p.parse_args()
    print(f"{args.value:g} qt = {convert(args.value):.6g} pt")

if __name__ == "__main__":
    main()
