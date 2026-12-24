import argparse

FACTOR = 947.813394499

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert energy from mj to btu.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in mj")
    args = p.parse_args()
    print(f"{args.value:g} mj = {convert(args.value):.6g} btu")

if __name__ == "__main__":
    main()
