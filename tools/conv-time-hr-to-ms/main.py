import argparse

FACTOR = 3600000

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert time from hr to ms.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in hr")
    args = p.parse_args()
    print(f"{args.value:g} hr = {convert(args.value):.6g} ms")

if __name__ == "__main__":
    main()
