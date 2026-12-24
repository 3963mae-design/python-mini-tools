import argparse

def main():
    p = argparse.ArgumentParser(description="Print the first N pentagonal numbers.")
    p.add_argument("n", type=int)
    args = p.parse_args()
    n = args.n
    print(' '.join(str(i*(3*i-1)//2) for i in range(1, n+1)))

if __name__ == "__main__":
    main()
