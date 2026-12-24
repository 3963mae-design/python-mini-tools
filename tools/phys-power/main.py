import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate mechanical power P = W / t.")
    p.add_argument("work", type=float)
    p.add_argument("time", type=float)
    args = p.parse_args()
    w = args.work
    t = args.time
    print(f'Power: {w / t:.4f} W')

if __name__ == "__main__":
    main()
