import argparse

FACTOR = 0.00980665

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert force from kgf to kn.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in kgf")
    args = p.parse_args()
    print(f"{args.value:g} kgf = {convert(args.value):.6g} kn")

if __name__ == "__main__":
    main()
