import argparse, math

def main():
    p = argparse.ArgumentParser(description="Compute tan(angle) where angle is given in degrees.")
    p.add_argument("degrees", type=float)
    args = p.parse_args()
    print(f"tan({args.degrees} deg) = {math.tan(math.radians(args.degrees)):.6f}")

if __name__ == "__main__":
    main()
