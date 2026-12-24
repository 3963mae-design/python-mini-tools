import argparse

FACTOR = 252.165391969

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert energy from btu to cal.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in btu")
    args = p.parse_args()
    print(f"{args.value:g} btu = {convert(args.value):.6g} cal")

if __name__ == "__main__":
    main()
