import argparse

FACTOR = 1000

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert time from sec to ms.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in sec")
    args = p.parse_args()
    print(f"{args.value:g} sec = {convert(args.value):.6g} ms")

if __name__ == "__main__":
    main()
