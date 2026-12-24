import argparse

def main():
    p = argparse.ArgumentParser(description="Print row N of Pascal's triangle.")
    p.add_argument("n", type=int)
    args = p.parse_args()
    n = args.n
    import math
    print(' '.join(str(math.comb(n, k)) for k in range(n+1)))

if __name__ == "__main__":
    main()
