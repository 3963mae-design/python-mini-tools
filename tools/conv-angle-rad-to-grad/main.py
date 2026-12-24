import argparse

FACTOR = 63.6619772367

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert angle from rad to grad.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in rad")
    args = p.parse_args()
    print(f"{args.value:g} rad = {convert(args.value):.6g} grad")

if __name__ == "__main__":
    main()
