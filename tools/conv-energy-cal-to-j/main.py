import argparse

FACTOR = 4.184

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert energy from cal to j.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in cal")
    args = p.parse_args()
    print(f"{args.value:g} cal = {convert(args.value):.6g} j")

if __name__ == "__main__":
    main()
