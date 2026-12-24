import argparse

def main():
    p = argparse.ArgumentParser(description="Convert power ratio to decibels (dB = 10*log10(P2/P1)).")
    p.add_argument("p1", type=float)
    p.add_argument("p2", type=float)
    args = p.parse_args()
    p1 = args.p1
    p2 = args.p2
    import math
    print(f'{10*math.log10(p2/p1):.4f} dB')

if __name__ == "__main__":
    main()
