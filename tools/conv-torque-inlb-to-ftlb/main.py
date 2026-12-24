import argparse

FACTOR = 0.083333333948

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert torque from inlb to ftlb.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in inlb")
    args = p.parse_args()
    print(f"{args.value:g} inlb = {convert(args.value):.6g} ftlb")

if __name__ == "__main__":
    main()
