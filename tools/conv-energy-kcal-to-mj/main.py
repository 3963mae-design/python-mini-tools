import argparse

FACTOR = 0.004184

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert energy from kcal to mj.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in kcal")
    args = p.parse_args()
    print(f"{args.value:g} kcal = {convert(args.value):.6g} mj")

if __name__ == "__main__":
    main()
