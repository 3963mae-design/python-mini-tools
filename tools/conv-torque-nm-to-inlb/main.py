import argparse

FACTOR = 8.85074571515

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert torque from nm to inlb.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in nm")
    args = p.parse_args()
    print(f"{args.value:g} nm = {convert(args.value):.6g} inlb")

if __name__ == "__main__":
    main()
