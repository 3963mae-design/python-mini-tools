import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate escape velocity sqrt(2GM/r).")
    p.add_argument("mass", type=float)
    p.add_argument("radius", type=float)
    args = p.parse_args()
    M = args.mass
    r = args.radius
    import math
    G=6.67430e-11
    print(f'Escape velocity: {math.sqrt(2*G*M/r):.2f} m/s')

if __name__ == "__main__":
    main()
