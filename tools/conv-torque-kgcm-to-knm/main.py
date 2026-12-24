import argparse

FACTOR = 9.80665e-05

def convert(value: float) -> float:
    return value * FACTOR

def main():
    p = argparse.ArgumentParser(description="Convert torque from kgcm to knm.")
    p.add_argument("value", type=float, nargs="?", default=1.0, help="Value in kgcm")
    args = p.parse_args()
    print(f"{args.value:g} kgcm = {convert(args.value):.6g} knm")

if __name__ == "__main__":
    main()
