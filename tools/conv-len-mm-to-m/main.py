import argparse

FACTOR = 0.001

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert length from mm to m.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in mm")
    args = p.parse_args()
    print(f"{args.value:g} mm = {convert(args.value):.6g} m")

if __name__ == "__main__":
    main()
