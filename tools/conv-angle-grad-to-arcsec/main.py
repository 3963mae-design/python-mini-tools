import argparse

FACTOR = 3240

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert angle from grad to arcsec.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in grad")
    args = p.parse_args()
    print(f"{args.value:g} grad = {convert(args.value):.6g} arcsec")

if __name__ == "__main__":
    main()
