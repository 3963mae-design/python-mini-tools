import argparse, math

def main():
    p = argparse.ArgumentParser(description="Compute cos(angle) where angle is given in degrees.")
    p.add_argument("degrees", type=float)
    args = p.parse_args()
    print(f"cos({args.degrees} deg) = {math.cos(math.radians(args.degrees)):.6f}")

if __name__ == "__main__":
    main()
