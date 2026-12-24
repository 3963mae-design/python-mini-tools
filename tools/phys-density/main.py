import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate density rho = m / V.")
    p.add_argument("mass", type=float)
    p.add_argument("volume", type=float)
    args = p.parse_args()
    m = args.mass
    v = args.volume
    print(f'Density: {m / v:.4f} kg/m^3')

if __name__ == "__main__":
    main()
