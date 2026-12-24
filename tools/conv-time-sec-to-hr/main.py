import argparse

FACTOR = 0.000277777777778

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert time from sec to hr.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in sec")
    args = p.parse_args()
    print(f"{args.value:g} sec = {convert(args.value):.6g} hr")

if __name__ == "__main__":
    main()
