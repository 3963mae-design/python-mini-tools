import argparse

FACTOR = 0.911344415281

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert speed from kph to fps.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in kph")
    args = p.parse_args()
    print(f"{args.value:g} kph = {convert(args.value):.6g} fps")

if __name__ == "__main__":
    main()
