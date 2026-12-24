import argparse, math

def main():
    p = argparse.ArgumentParser(description="Compute sin(angle) where angle is given in degrees.")
    p.add_argument("degrees", type=float)
    args = p.parse_args()
    print(f"sin({args.degrees} deg) = {math.sin(math.radians(args.degrees)):.6f}")

if __name__ == "__main__":
    main()
