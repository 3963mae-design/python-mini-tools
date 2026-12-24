import argparse

FACTOR = 1000

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert energy from kwh to wh.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in kwh")
    args = p.parse_args()
    print(f"{args.value:g} kwh = {convert(args.value):.6g} wh")

if __name__ == "__main__":
    main()
