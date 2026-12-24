import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate pressure P = F / A.")
    p.add_argument("force", type=float)
    p.add_argument("area", type=float)
    args = p.parse_args()
    f = args.force
    a = args.area
    print(f'Pressure: {f / a:.4f} Pa')

if __name__ == "__main__":
    main()
