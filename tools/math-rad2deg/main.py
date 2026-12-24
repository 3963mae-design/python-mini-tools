import argparse, math

def main():
    p = argparse.ArgumentParser(description="Convert radians to degrees.")
    p.add_argument("x", type=float)
    args = p.parse_args()
    x = args.x
    print(math.degrees(x))

if __name__ == "__main__":
    main()
