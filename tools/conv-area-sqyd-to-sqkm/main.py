import argparse

FACTOR = 8.3612736e-07

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert area from sqyd to sqkm.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in sqyd")
    args = p.parse_args()
    print(f"{args.value:g} sqyd = {convert(args.value):.6g} sqkm")

if __name__ == "__main__":
    main()
