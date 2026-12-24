import argparse

FACTOR = 0.867961654675

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert torque from kgcm to inlb.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in kgcm")
    args = p.parse_args()
    print(f"{args.value:g} kgcm = {convert(args.value):.6g} inlb")

if __name__ == "__main__":
    main()
