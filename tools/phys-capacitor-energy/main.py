import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate energy stored in a capacitor E = 0.5*C*V^2.")
    p.add_argument("cap_f", type=float)
    p.add_argument("voltage", type=float)
    args = p.parse_args()
    C = args.cap_f
    V = args.voltage
    print(f'Energy: {0.5*C*V*V:.6e} J')

if __name__ == "__main__":
    main()
