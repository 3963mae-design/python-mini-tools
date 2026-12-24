import argparse

FACTOR = 0.00109361329834

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert length from mm to yd.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in mm")
    args = p.parse_args()
    print(f"{args.value:g} mm = {convert(args.value):.6g} yd")

if __name__ == "__main__":
    main()
