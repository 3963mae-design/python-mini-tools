import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate linear momentum p = m * v.")
    p.add_argument("mass", type=float)
    p.add_argument("velocity", type=float)
    args = p.parse_args()
    m = args.mass
    v = args.velocity
    print(f'Momentum: {m * v:.4f} kg*m/s')

if __name__ == "__main__":
    main()
