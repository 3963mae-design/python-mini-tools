import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate force F = m * a (Newton's second law).")
    p.add_argument("mass", type=float)
    p.add_argument("accel", type=float)
    args = p.parse_args()
    m = args.mass
    a = args.accel
    print(f'Force: {m * a:.4f} N')

if __name__ == "__main__":
    main()
