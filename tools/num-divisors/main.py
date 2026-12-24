import argparse

def main():
    p = argparse.ArgumentParser(description="List all positive divisors of an integer.")
    p.add_argument("n", type=int)
    args = p.parse_args()
    n = args.n
    import math
    ds=set()
    for i in range(1, math.isqrt(abs(n))+1):
        if n%i==0:
            ds.add(i); ds.add(abs(n)//i)
    print(' '.join(map(str, sorted(ds))))

if __name__ == "__main__":
    main()
