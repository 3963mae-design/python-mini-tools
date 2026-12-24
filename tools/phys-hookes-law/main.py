import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate spring force F = -k*x and elastic PE = 0.5*k*x^2.")
    p.add_argument("k", type=float)
    p.add_argument("x", type=float)
    args = p.parse_args()
    k = args.k
    x = args.x
    print(f'Force: {k*x:.4f} N\nElastic PE: {0.5*k*x*x:.4f} J')

if __name__ == "__main__":
    main()
