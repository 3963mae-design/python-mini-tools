import argparse

FACTOR = 4.62962962963e-05

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert angle from arcmin to turn.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in arcmin")
    args = p.parse_args()
    print(f"{args.value:g} arcmin = {convert(args.value):.6g} turn")

if __name__ == "__main__":
    main()
