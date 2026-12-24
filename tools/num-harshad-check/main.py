import argparse

def main():
    p = argparse.ArgumentParser(description="Check if a positive integer is a Harshad (Niven) number.")
    p.add_argument("n", type=int)
    args = p.parse_args()
    n = args.n
    s=sum(int(c) for c in str(abs(n)))
    print(f'{n}: harshad={s!=0 and n%s==0}')

if __name__ == "__main__":
    main()
