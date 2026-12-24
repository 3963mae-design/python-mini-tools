import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate RC circuit time constant tau = R * C.")
    p.add_argument("resistance", type=float)
    p.add_argument("capacitance", type=float)
    args = p.parse_args()
    R = args.resistance
    C = args.capacitance
    print(f'Time constant (tau): {R*C:.6e} s')

if __name__ == "__main__":
    main()
