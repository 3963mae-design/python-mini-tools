import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate centripetal force Fc = m*v^2/r.")
    p.add_argument("mass", type=float)
    p.add_argument("velocity", type=float)
    p.add_argument("radius", type=float)
    args = p.parse_args()
    m = args.mass
    v = args.velocity
    r = args.radius
    print(f'Centripetal Force: {m*v*v/r:.4f} N')

if __name__ == "__main__":
    main()
