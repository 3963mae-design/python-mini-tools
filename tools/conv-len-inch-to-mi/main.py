import argparse

FACTOR = 1.57828282828e-05

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert length from inch to mi.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in inch")
    args = p.parse_args()
    print(f"{args.value:g} inch = {convert(args.value):.6g} mi")

if __name__ == "__main__":
    main()
