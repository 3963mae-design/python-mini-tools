import argparse

def main():
    p = argparse.ArgumentParser(description="Print the first N Catalan numbers.")
    p.add_argument("n", type=int)
    args = p.parse_args()
    n = args.n
    import math
    print(' '.join(str(math.comb(2*i,i)//(i+1)) for i in range(max(0,n))))

if __name__ == "__main__":
    main()
