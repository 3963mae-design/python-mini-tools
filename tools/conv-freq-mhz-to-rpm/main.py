import argparse

FACTOR = 60000000

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert frequency from mhz to rpm.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in mhz")
    args = p.parse_args()
    print(f"{args.value:g} mhz = {convert(args.value):.6g} rpm")

if __name__ == "__main__":
    main()
