import argparse

FACTOR = 1.15212462972

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert torque from inlb to kgcm.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in inlb")
    args = p.parse_args()
    print(f"{args.value:g} inlb = {convert(args.value):.6g} kgcm")

if __name__ == "__main__":
    main()
