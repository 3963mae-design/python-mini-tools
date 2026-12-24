import argparse

FACTOR = 224.808943871

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert force from kn to lbf.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in kn")
    args = p.parse_args()
    print(f"{args.value:g} kn = {convert(args.value):.6g} lbf")

if __name__ == "__main__":
    main()
