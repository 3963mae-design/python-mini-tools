import argparse

FACTOR = 9.31322574615e-10

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert data size from kib to tib.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in kib")
    args = p.parse_args()
    print(f"{args.value:g} kib = {convert(args.value):.6g} tib")

if __name__ == "__main__":
    main()
