import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate mechanical work W = F * d.")
    p.add_argument("force", type=float)
    p.add_argument("distance", type=float)
    args = p.parse_args()
    f = args.force
    d = args.distance
    print(f'Work: {f * d:.4f} J')

if __name__ == "__main__":
    main()
