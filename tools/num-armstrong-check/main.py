import argparse

def main():
    p = argparse.ArgumentParser(description="Check whether an integer is an Armstrong (narcissistic) number.")
    p.add_argument("n", type=int)
    args = p.parse_args()
    n = args.n
    ds=[int(c) for c in str(abs(n))]
    k=len(ds)
    print(f'{n}: armstrong={sum(d**k for d in ds)==abs(n)}')

if __name__ == "__main__":
    main()
