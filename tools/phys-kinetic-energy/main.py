import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate kinetic energy KE = 0.5 * m * v^2.")
    p.add_argument("mass", type=float)
    p.add_argument("velocity", type=float)
    args = p.parse_args()
    m = args.mass
    v = args.velocity
    print(f'Kinetic Energy: {0.5 * m * v * v:.4f} J')

if __name__ == "__main__":
    main()
