import argparse

FACTOR = 0.860420650096

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert energy from wh to kcal.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in wh")
    args = p.parse_args()
    print(f"{args.value:g} wh = {convert(args.value):.6g} kcal")

if __name__ == "__main__":
    main()
