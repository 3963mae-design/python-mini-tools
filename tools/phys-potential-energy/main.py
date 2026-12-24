import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate gravitational potential energy PE = m * g * h.")
    p.add_argument("mass", type=float)
    p.add_argument("height", type=float)
    args = p.parse_args()
    m = args.mass
    h = args.height
    print(f'Potential Energy: {m * 9.80665 * h:.4f} J')

if __name__ == "__main__":
    main()
