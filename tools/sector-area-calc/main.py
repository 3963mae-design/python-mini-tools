import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate area and arc length of a circular sector.")
    p.add_argument("radius", type=float)
    p.add_argument("angle_deg", type=float)
    args = p.parse_args()
    r = args.radius
    deg = args.angle_deg
    import math
    rad = math.radians(deg)
    print(f'Arc length: {r*rad:.4f}\nArea: {0.5*r*r*rad:.4f}')

if __name__ == "__main__":
    main()
