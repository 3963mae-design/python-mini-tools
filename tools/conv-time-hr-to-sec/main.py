import argparse

FACTOR = 3600

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert time from hr to sec.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in hr")
    args = p.parse_args()
    print(f"{args.value:g} hr = {convert(args.value):.6g} sec")

if __name__ == "__main__":
    main()
