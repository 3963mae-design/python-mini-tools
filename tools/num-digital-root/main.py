import argparse

def main():
    p = argparse.ArgumentParser(description="Compute the digital root of a non-negative integer.")
    p.add_argument("n", type=int)
    args = p.parse_args()
    n = args.n
    print(0 if n==0 else 1+(abs(n)-1)%9)

if __name__ == "__main__":
    main()
