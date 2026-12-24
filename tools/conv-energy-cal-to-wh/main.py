import argparse

FACTOR = 0.00116222222222

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert energy from cal to wh.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in cal")
    args = p.parse_args()
    print(f"{args.value:g} cal = {convert(args.value):.6g} wh")

if __name__ == "__main__":
    main()
