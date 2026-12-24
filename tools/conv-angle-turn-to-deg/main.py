import argparse

FACTOR = 360

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert angle from turn to deg.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in turn")
    args = p.parse_args()
    print(f"{args.value:g} turn = {convert(args.value):.6g} deg")

if __name__ == "__main__":
    main()
