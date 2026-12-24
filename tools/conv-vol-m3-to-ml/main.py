import argparse

FACTOR = 1000000

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert volume from m3 to ml.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in m3")
    args = p.parse_args()
    print(f"{args.value:g} m3 = {convert(args.value):.6g} ml")

if __name__ == "__main__":
    main()
