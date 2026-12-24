import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate Newtonian gravitational force between two masses.")
    p.add_argument("m1", type=float)
    p.add_argument("m2", type=float)
    p.add_argument("r", type=float)
    args = p.parse_args()
    m1 = args.m1
    m2 = args.m2
    r = args.r
    G=6.67430e-11
    print(f'Force: {G*m1*m2/(r*r):.6e} N')

if __name__ == "__main__":
    main()
