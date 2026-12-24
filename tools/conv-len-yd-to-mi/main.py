import argparse

FACTOR = 0.000568181818182

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert length from yd to mi.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in yd")
    args = p.parse_args()
    print(f"{args.value:g} yd = {convert(args.value):.6g} mi")

if __name__ == "__main__":
    main()
