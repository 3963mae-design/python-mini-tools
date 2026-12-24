import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate electrostatic force between two point charges.")
    p.add_argument("q1", type=float)
    p.add_argument("q2", type=float)
    p.add_argument("r", type=float)
    args = p.parse_args()
    q1 = args.q1
    q2 = args.q2
    r = args.r
    k=8.9875517923e9
    print(f'Force: {k*q1*q2/(r*r):.6e} N')

if __name__ == "__main__":
    main()
