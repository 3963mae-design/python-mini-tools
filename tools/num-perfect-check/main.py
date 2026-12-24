import argparse

def main():
    p = argparse.ArgumentParser(description="Check whether a positive integer is a perfect number.")
    p.add_argument("n", type=int)
    args = p.parse_args()
    n = args.n
    divs=[d for d in range(1, n//2+1) if n%d==0]
    print(f'{n}: perfect={sum(divs)==n} (divisor sum={sum(divs)})')

if __name__ == "__main__":
    main()
