import argparse

FACTOR = 0.00011959900463

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert area from sqcm to sqyd.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in sqcm")
    args = p.parse_args()
    print(f"{args.value:g} sqcm = {convert(args.value):.6g} sqyd")

if __name__ == "__main__":
    main()
