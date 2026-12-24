import argparse

def main():
    p = argparse.ArgumentParser(description="Check whether an integer is a power of two.")
    p.add_argument("n", type=int)
    args = p.parse_args()
    n = args.n
    print(f'{n}: power_of_two={n>0 and (n&(n-1))==0}')

if __name__ == "__main__":
    main()
