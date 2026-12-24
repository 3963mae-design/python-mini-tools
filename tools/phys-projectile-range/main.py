import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate projectile horizontal range and max height.")
    p.add_argument("speed", type=float)
    p.add_argument("angle_deg", type=float)
    args = p.parse_args()
    v = args.speed
    deg = args.angle_deg
    import math
    g=9.80665
    rad=math.radians(deg)
    print(f'Range: {v*v*math.sin(2*rad)/g:.4f} m\nMax height: {(v*math.sin(rad))**2/(2*g):.4f} m')

if __name__ == "__main__":
    main()
