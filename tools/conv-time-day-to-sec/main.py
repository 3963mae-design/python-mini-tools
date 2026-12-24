import argparse

FACTOR = 86400

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert time from day to sec.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in day")
    args = p.parse_args()
    print(f"{args.value:g} day = {convert(args.value):.6g} sec")

if __name__ == "__main__":
    main()
