import argparse

FACTOR = 0.01

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert area from ha to sqkm.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in ha")
    args = p.parse_args()
    print(f"{args.value:g} ha = {convert(args.value):.6g} sqkm")

if __name__ == "__main__":
    main()
