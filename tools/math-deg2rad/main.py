import argparse, math

def main():
    p = argparse.ArgumentParser(description="Convert degrees to radians.")
    p.add_argument("x", type=float)
    args = p.parse_args()
    x = args.x
    print(math.radians(x))

if __name__ == "__main__":
    main()
