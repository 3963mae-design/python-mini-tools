import argparse

FACTOR = 0.00011298483

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert torque from inlb to knm.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in inlb")
    args = p.parse_args()
    print(f"{args.value:g} inlb = {convert(args.value):.6g} knm")

if __name__ == "__main__":
    main()
