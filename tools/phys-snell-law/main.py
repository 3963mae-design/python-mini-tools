import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate refracted angle using Snell's law (degrees).")
    p.add_argument("n1", type=float)
    p.add_argument("theta1", type=float)
    p.add_argument("n2", type=float)
    args = p.parse_args()
    n1 = args.n1
    t1 = args.theta1
    n2 = args.n2
    import math
    s=n1*math.sin(math.radians(t1))/n2
    print('Total internal reflection' if abs(s)>1 else f'Theta2: {math.degrees(math.asin(s)):.4f} deg')

if __name__ == "__main__":
    main()
